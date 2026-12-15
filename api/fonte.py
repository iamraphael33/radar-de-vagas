"""API interna de recuperação de evidências. Apenas biblioteca padrão."""
import hashlib, json, math, os
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.request import urlopen, Request

BASE = Path(__file__).parent
def fetch(url, data=None):
    request = Request(url, data=json.dumps(data).encode() if data else None,
                      headers={'Content-Type':'application/json'})
    with urlopen(request, timeout=120) as response:
        return json.loads(response.read(2_000_000))

def embed(texts):
    return fetch('http://ollama:11434/api/embed',
                 {'model':os.getenv('EMBED_MODEL','nomic-embed-text'),'input':texts})['embeddings']

def cosine(a,b):
    den = math.hypot(*a)*math.hypot(*b)
    return sum(x*y for x,y in zip(a,b,strict=True))/den if den else 0

def rank(jobs, profile, vectorize=embed):
    skills = {s.strip().casefold() for s in profile['competencias']}
    parts = profile['trechos']
    if not parts or not isinstance(jobs,list):
        raise ValueError('Entrada inválida')
    texts, rows, seen = [], [], set()
    for job in jobs[:20]:
        if not isinstance(job['requisitos'],list) or not job['id']:
            raise ValueError('Vaga inválida')
        req = {s.strip().casefold():s.strip() for s in job['requisitos'] if s.strip()}
        if not req:
            continue
        key = hashlib.sha256(json.dumps([profile,job],sort_keys=True).encode()).hexdigest()
        if key in seen:
            continue
        seen.add(key)
        missing = [v for k,v in req.items() if k not in skills]
        rows.append(dict(chave=key,titulo=job['titulo'],id=job['id'],faltam=missing,
                         cobertura=math.floor(100*(len(req)-len(missing))/len(req)+0.5)))
        texts.append(job['titulo']+' '+', '.join(req.values()))
    if not rows:
        return []
    vectors = vectorize(parts+texts)
    for row,q in zip(rows,vectors[len(parts):],strict=True):
        indices = sorted(range(len(parts)),key=lambda i:cosine(q,vectors[i]),reverse=True)
        row['evidencias'] = [parts[i] for i in indices[:2]]
    return sorted(rows,key=lambda r:-r['cobertura'])

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path!='/vagas':
            return self.send_error(404)
        try:
            path = Path('/privado/perfil.json')
            profile = json.loads((path if path.exists() else BASE/'perfil.json').read_text())
            url = os.getenv('VAGAS_URL')
            if url and not url.startswith('https://'):
                raise ValueError('Use HTTPS')
            jobs = fetch(url) if url else json.loads((BASE/'exemplo.json').read_text())
            data = json.dumps({'vagas':rank(jobs,profile)}).encode()
        except Exception as error:
            print(type(error).__name__,flush=True)
            return self.send_error(502,'Confira entrada e modelo de embeddings')
        self.send_response(200)
        self.send_header('Content-Type','application/json')
        self.end_headers()
        self.wfile.write(data)

if __name__=='__main__':
    HTTPServer(('0.0.0.0',8000),Handler).serve_forever()
