"""AI-LABS 6.0 departments: registry, agents, routing and overlap audit."""
import json
from pathlib import Path
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import overlap  # noqa: E402
import skillaudit  # noqa: E402
from orchestration import mcp_server  # noqa: E402
from orchestration.departments import ROLES, registry, route, summary  # noqa: E402
from orchestration.retrieval import rank  # noqa: E402

SPEC = json.loads((ROOT/'orchestration/departments.json').read_text('utf-8'))
CASES = json.loads((ROOT/'orchestration/department_cases.json').read_text('utf-8'))
NAMES = ['Inteligência artificial e orquestração', 'Engenharia de software', 'Frontend e desenvolvimento web',
         'Backend e APIs', 'Banco de dados', 'Design e experiência do usuário', 'Gráficos 3D e animações',
         'Desenvolvimento mobile', 'Cibersegurança defensiva', 'Cloud e infraestrutura',
         'Comunicação e transmissão digital', 'Jogos e experiências interativas', 'Automação e produtividade',
         'Testes, qualidade e desempenho', 'Gestão de projetos e publicação', 'Educação',
         'Marketing e produção de conteúdo', 'Administração empresarial',
         'Análise de dados e pesquisa de mercado', 'Gestão financeira']


class Registry(unittest.TestCase):
    def test_twenty_departments(self):
        deps = SPEC['departments']
        self.assertEqual([d['pt'] for d in deps], NAMES)
        self.assertEqual([d['order'] for d in deps], list(range(1, 21)))
        self.assertEqual({d['id'] for d in deps if d['regulated']}, {'education', 'business', 'finance'})

    def test_each_skill_counted_once(self):
        catalog = json.loads((ROOT/'catalog.json').read_text('utf-8'))
        own = [e for e in catalog if e['category'] == 'skills' and e['path'] == f"skills/{e['name']}/SKILL.md"]
        self.assertTrue(all(e['author'] == 'EloNext' for e in own))
        members = [n for d in registry().values() for n in d['skills']]
        self.assertEqual(sorted(members), sorted(e['name'] for e in own))
        self.assertEqual(len(members), len(set(members)))
        for e in own:
            meta, _ = skillaudit.frontmatter((ROOT/e['path']).read_text('utf-8'))
            self.assertEqual(meta['metadata']['department'], e['department'], e['name'])
            self.assertEqual(e['area'], registry()[e['department']]['pt'])
        self.assertEqual(sum(r['skills'] for r in summary()), len(own))

    def test_one_agent_per_role(self):
        for dep in SPEC['departments']:
            roles = list(dep['agents'].values())
            self.assertEqual(len(roles), len(set(roles)), dep['id'])
            self.assertTrue(set(roles) <= set(ROLES))
            for agent in dep['agents']:
                self.assertTrue((ROOT/f'agents/{agent}.toml').is_file(), agent)

    def test_complete_departments(self):
        # Only departments that really have 20 skills and three roles count.
        complete = {r['id'] for r in summary() if r['complete']}
        self.assertIn('ai', complete)
        for row in summary():
            if row['complete']:
                self.assertGreaterEqual(row['skills'], SPEC['target']['skills_per_department'])
                self.assertEqual(row['roles'], sorted(ROLES))


class Agents6(unittest.TestCase):
    def test_contract_and_permissions(self):
        for dep in SPEC['departments']:
            if dep['id'] not in SPEC['standard_6']:
                continue
            covered = set()
            for agent, role in dep['agents'].items():
                data = tomllib.loads((ROOT/f'agents/{agent}.toml').read_text('utf-8'))
                text = data['developer_instructions']
                for section in overlap.CONTRACT:
                    self.assertIn(section+':', text, (agent, section))
                listed = text.split('Skills autorizadas:')[1].split('\n')[0]
                names = {n.strip(' .') for n in listed.split('.')[0].split(',')}
                self.assertTrue(names <= {s for d in registry().values() for s in d['skills']}, agent)
                covered |= names
                if role == 'auditor':
                    self.assertEqual(data['sandbox_mode'], 'read-only')
                    self.assertIn('não aprova trabalho do qual participou', text)
                if role == 'planner':
                    self.assertEqual(data['sandbox_mode'], 'read-only')
            self.assertTrue(set(registry()[dep['id']]['skills']) <= covered, dep['id'])


class Routing(unittest.TestCase):
    def test_department_filter(self):
        rows = rank('avaliar respostas do modelo com juiz', department='ai')
        self.assertTrue(rows)
        self.assertTrue(set(rows) <= set(registry()['ai']['skills']))
        with self.assertRaises(ValueError):
            # All 20 departments have skills since batch 20; an unknown one is refused.
            rank('x', department='unknown')

    def test_cases(self):
        # Cases written before routing existed. Departments without skills
        # cannot be routed and are reported, not counted as passes.
        possible = [(q, t) for q, t in CASES['single'] if registry()[t[0]]['skills']]
        hits = sum(t[0] in [d['id'] for d in route(q)['departments']] for q, t in possible)
        # 2026-12-14: 32 of 32 possible (top1 27).
        self.assertGreaterEqual(hits, 30)
        recall = sum(len(set(t) & {d['id'] for d in route(q)['departments']}) / len(t)
                     for q, t in CASES['multi']) / len(CASES['multi'])
        self.assertGreaterEqual(recall, 0.8)  # 0.85 on 2026-12-14
        self.assertTrue(route(CASES['multi'][0][0])['multi'])

    def test_one_registry_per_route(self):
        from unittest.mock import patch
        from orchestration import departments
        query = 'pipeline de RAG com citações'
        with patch.object(departments, 'registry', wraps=registry) as lookup:
            result = route(query)
            self.assertEqual(result['departments'][0]['id'], 'ai')
            lookup.assert_called_once_with()
            route('Android')
            self.assertEqual(lookup.call_count, 2)

    def test_route_precision(self):
        # A longer route list would raise recall for free; keep it short.
        # 2026-12-14, limit 5: 3.26 departments on average (2.92 with limit 4).
        from orchestration.benchmark import CASES as BENCH
        sizes = [len(route(q)['departments']) for q, _ in BENCH]
        self.assertLessEqual(sum(sizes) / len(sizes), 3.5)

    def test_route_shape(self):
        result = route('montar um pipeline de RAG com citações para a base de conhecimento')
        first = result['departments'][0]
        self.assertEqual(first['id'], 'ai')
        self.assertEqual(set(first['agents']), set(ROLES))
        self.assertLessEqual(len(first['skills']), 3)
        with self.assertRaises(ValueError):
            route('')

    def test_mcp(self):
        self.assertEqual(len(mcp_server.list_departments()), 20)
        self.assertIn('rag-engineering', mcp_server.find_skills('RAG com citações', 3, 'ai'))
        self.assertIn('departments', mcp_server.route_task('custo da API do modelo'))
        with self.assertRaises(ValueError):
            mcp_server.find_skills('x', 3, 'unknown')


class Overlap(unittest.TestCase):
    def test_audit_clean(self):
        report = overlap.audit()
        self.assertEqual(report['pending'], [])
        self.assertEqual(report['errors'], [])
        self.assertEqual(report['cycles'], [])
        self.assertEqual(report['near_copies'], [])

    def test_signals(self):
        self.assertGreater(overlap.cosine('busca híbrida com BM25', 'busca BM25 híbrida'), 0.9)
        self.assertEqual(overlap.cosine('use quando', 'não use para'), 0.0)
        self.assertEqual(overlap.jaccard(set(), set()), 0.0)

    def test_matrix_current(self):
        self.assertEqual((ROOT/'docs/departments.md').read_text('utf-8'), overlap.markdown())


if __name__ == '__main__':
    unittest.main()
