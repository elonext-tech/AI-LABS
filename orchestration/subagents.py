"""Subagent coordination (central function 02) for local workers.

run_plan() executes the steps of an orchestrator plan in waves: every step whose
dependencies are done runs, in parallel when ready_steps() allows it (different
departments and owners). Each step receives the outputs of the steps it depends
on (its inbox), and the result goes back to the caller with timings.

Workers are plain callables chosen by the caller: a local command, a check, or a
model adapter that a person approved. An audit step never runs the executor's
callable: it calls the auditor callable, which must verify the evidence on its
own, and VerificationLoop refuses approval by the executor.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import time

from .central import VerificationLoop, ready_steps


class StepFailed(RuntimeError):
    pass


def _timed(worker, step, inbox):
    t0 = time.perf_counter()
    result = worker(step, inbox)
    return result, time.perf_counter() - t0


def run_plan(steps, workers, max_parallel=4, timeout=None):
    """workers maps a step kind ('plan', 'execute', 'test', 'audit', 'research',
    'answer', 'review') to callable(step, inbox) -> dict(ok=bool, evidence=str, ...).
    Returns dict(trace=[...], waves=n, seconds=float, ok=bool).
    timeout detects a late worker but cannot stop a thread: callers needing
    a hard deadline must use a separately bounded process/container worker."""
    if type(max_parallel) is not int or max_parallel < 1:
        raise ValueError('max_parallel must be a positive integer')
    # Do not allow worker mutations of dependencies or previous evidence to
    # change the plan or bypass verification. Callables remain trusted adapters.
    steps = deepcopy(list(steps))
    workers = dict(workers)
    ids = {s['id'] for s in steps}
    if len(ids) != len(steps):
        raise ValueError('Duplicate step IDs in the plan')
    for s in steps:
        missing = set(s['after']) - ids
        if missing:
            raise ValueError(f"{s['id']} depends on unknown steps {sorted(missing)}")
        if s['kind'] not in workers:
            raise ValueError(f"No worker for step kind {s['kind']}")
    by_id = {s['id']: s for s in steps}
    for s in steps:
        if s['kind'] != 'audit':
            continue
        # Require a prior tested execution (direct or via a test step).
        # The final integration step also needs its own test, not a prior audit.
        tests = [by_id[a] for a in s['after']]
        if not tests or any(t['kind'] != 'test' or not t['after'] or
                            any(by_id[a]['kind'] != 'execute' for a in t['after'])
                            for t in tests):
            raise ValueError('Every audit dependency must test an execution')
        ancestors, pending = set(), list(s['after'])
        while pending:
            sid = pending.pop()
            if sid not in ancestors:
                ancestors.add(sid)
                pending.extend(by_id[sid]['after'])
        executed = [by_id[a] for a in ancestors if by_id[a]['kind'] == 'execute']
        if not executed or any(s['owner'] == e['owner'] for e in executed):
            raise ValueError('Audit requires tested execution and a different owner')
        if workers['audit'] is workers['execute'] or workers['audit'] is workers['test']:
            raise ValueError('Audit requires a separate callable')
    done, outputs, trace, waves = set(), {}, [], 0
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=max(1, max_parallel)) as pool:
        while len(done) < len(steps):
            wave = ready_steps(steps, done)[:max_parallel]
            if not wave:
                raise ValueError('Cycle or unsatisfiable dependencies in the plan')
            waves += 1
            futures = {}
            for s in wave:
                inbox = deepcopy({a: outputs[a] for a in s['after']})
                futures[s['id']] = (s, pool.submit(_timed, workers[s['kind']], deepcopy(s), inbox))
            for sid, (s, fut) in futures.items():
                result, seconds = fut.result(timeout=timeout)
                if not isinstance(result, dict) or type(result.get('ok')) is not bool:
                    raise StepFailed(f'{sid}: worker must return a boolean ok field')
                if result['ok'] and (not isinstance(result.get('evidence'), str)
                                     or not result['evidence'].strip()):
                    raise StepFailed(f'{sid}: successful worker returned no evidence')
                if timeout is not None and seconds > timeout:
                    raise TimeoutError(f'{sid}: worker exceeded cooperative deadline')
                if s['kind'] == 'audit' and result['ok']:
                    for tid in s['after']:
                        if by_id[tid]['kind'] != 'test':
                            continue
                        for eid in by_id[tid]['after']:
                            if by_id[eid]['kind'] == 'execute':
                                if audited(by_id[eid]['owner'], s['owner'], outputs[tid]['ok'],
                                           outputs[tid]['evidence'], result['ok']) != 'validated':
                                    raise StepFailed(f'{sid}: audit not validated')
                outputs[sid] = deepcopy(result)
                trace.append(dict(id=sid, owner=s['owner'], kind=s['kind'], wave=waves, ok=bool(result['ok']),
                                  seconds=round(seconds, 3),
                                  evidence=str(result.get('evidence', ''))[:500]))
                if not result['ok']:
                    return dict(trace=trace, waves=waves, ok=False, failed=sid,
                                seconds=round(time.perf_counter() - start, 3))
                done.add(sid)
    return dict(trace=trace, waves=waves, ok=True, seconds=round(time.perf_counter() - start, 3))


def audited(executor, auditor, test_ok, evidence, auditor_verdict, findings=''):
    """Pass one executed step through VerificationLoop: the test needs evidence and
    only the independent auditor can approve."""
    loop = VerificationLoop(executor, auditor)
    for phase in ('plan', 'select', 'execute', 'test'):
        loop.advance(phase)
    nxt = loop.test_result(test_ok, evidence)
    if nxt != 'audit':
        return nxt
    loop.advance('audit')
    return loop.audit(auditor, auditor_verdict, findings)

