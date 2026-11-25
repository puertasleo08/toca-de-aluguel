import json, os, re

mapping = [
    ('steps/664/output.txt', 'tools/blog_corpus/documentos-para-comprar-apartamento.json', 'KW1'),
    ('steps/668/output.txt', 'tools/blog_corpus/quanto-custa-escritura-e-registro-de-imovel.json', 'KW2'),
    ('steps/669/output.txt', 'tools/blog_corpus/apartamento-na-planta-ou-pronto.json', 'KW3'),
    ('steps/670/output.txt', 'tools/blog_corpus/regras-para-usar-fgts-na-compra-de-imovel.json', 'KW4'),
    ('steps/671/output.txt', 'tools/blog_corpus/o-que-olhar-antes-de-comprar-apartamento-usado.json', 'KW5'),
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
        h2s = [h.strip() for h in re.findall(r'^##\s+(.+)$', md, re.M)][:5]
        title = w.get('title', '')[:55]
        print(f'  {i+1}. {title} ({wc}w) -> H2: {h2s}')
