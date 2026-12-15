import json, unittest
from api.fonte import rank, BASE, cosine

class Radar(unittest.TestCase):
    def test_fila(self):
        jobs=json.loads((BASE/'exemplo.json').read_text())
        profile=json.loads((BASE/'perfil.json').read_text())
        rows=rank(jobs+jobs,profile,lambda _: [[1,0],[0,1],[-1,0],[1,0],[0,1]])
        self.assertEqual([v['cobertura'] for v in rows],[75,33])
        self.assertEqual(rows[0]['faltam'],['Docker'])
        self.assertEqual(rows[1]['evidencias'][0],profile['trechos'][1])
    def test_vazio(self):
        self.assertEqual(rank([],{'competencias':[],'trechos':['teste']}),[])
        self.assertEqual(cosine([0,0],[0,1]),0)
    def test_fluxo(self):
        with open('workflows/Radar-2.json') as f:
            w=json.load(f)
        names={n['name'] for n in w['nodes']}
        self.assertFalse(w['active'])
        self.assertEqual(len(names),len(w['nodes']))
        for origin,edges in w['connections'].items():
            self.assertIn(origin,names)
            for outputs in edges.values():
                self.assertIn(outputs[0][0]['node'],names)
        self.assertTrue(next(n for n in w['nodes'] if n['type'].endswith('.telegram'))['disabled'])
