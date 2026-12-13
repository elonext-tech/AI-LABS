"""Run fixed JSON checks in a disposable container. No host paths or shell."""
import subprocess

IMAGE = 'python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016'
CHECKS = {
    'json': 'import json,sys\ntry: json.load(sys.stdin)\nexcept ValueError: sys.exit(3)',
    'sum': 'import json,sys\ntry: x=json.load(sys.stdin)\nexcept ValueError: sys.exit(3)\nsys.exit(0 if type(x) is dict and type(x.get("total")) is int and x=={"total":42} else 3)',
}
# Exit 3 means "checked and rejected". Docker itself uses 1 and 125-127 for
# daemon or image errors, which must never be mistaken for a rejection.
REJECTED = 3


def verify(name, data):
    if name not in CHECKS or not isinstance(data, str) or len(data.encode()) > 65536:
        raise ValueError('Invalid check or input')
    cmd = ['docker', 'run', '--pull=never', '--rm', '-i', '--network=none',
           '--read-only', '--cap-drop=ALL', '--security-opt=no-new-privileges',
           '--pids-limit=16', '--memory=96m', '--cpus=0.5', '--user=65534:65534',
           IMAGE, 'python', '-I', '-B', '-c', CHECKS[name]]
    result = subprocess.run(cmd, input=data.encode(), stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL, timeout=15)
    if result.returncode not in (0, REJECTED):
        raise RuntimeError('Isolated runtime unavailable')
    return result.returncode == 0
