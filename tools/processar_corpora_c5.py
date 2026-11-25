import json, os, re

mapping = [
    ('steps/756/output.txt', 'tools/blog_corpus/morar-em-santo-amaro-vale-a-pena.json', 'KW1'),
    ('steps/757/output.txt', 'tools/blog_corpus/chacara-santo-antonio-ou-alto-da-boa-vista.json', 'KW2'),
    ('steps/758/output.txt', 'tools/blog_corpus/vale-a-pena-investir-em-studio-para-alugar.json', 'KW3'),
    ('steps/759/output.txt', 'tools/blog_corpus/diferenca-cobertura-duplex-e-linear.json', 'KW4'),
    ('steps/760/output.txt', 'tools/blog_corpus/vantagens-de-morar-em-condominio-fechado.json', 'KW5'),
]

base = r'C:\Users\leo\.gemini\antigravity\brain\cddc75db-8640-4d5a-9db7-6100cc365bd6\.system_generated'

for src_rel, dst, label in mapping:
    src = os.path.join(base, src_rel)
    with open(src, 'r', encoding='utf-8') as f:
        data = json.load(f)
    with open(dst, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    webs = data.get('data', {}).get('web', [])
    print(f'=== {label}: {dst} ({len(webs)} results) ===')
    for i, w in enumerate(webs[:8]):
        md = w.get('markdown', '')
        wc = len(re.findall(r'\b\w+\b', md))
        h2s = [h.strip() for h in re.findall(r'^##\s+(.+)$', md, re.M)][:4]
        title = w.get('title', '')[:55]
        print(f'  {i+1}. {title} ({wc}w) -> H2: {h2s}')
