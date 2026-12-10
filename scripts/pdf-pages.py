#!/usr/bin/env python3
"""Converte o PDF de um case em páginas WebP para o modal do case.

Uso: python3 scripts/pdf-pages.py <id-do-case> <arquivo.pdf>
Gera public/cases/<id>/NN-1920.webp e NN-960.webp e atualiza src/data/cases.json
(número de páginas e proporção). Precisa do pdftoppm (poppler) e do Pillow.
"""
import json, pathlib, subprocess, sys, tempfile
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
case_id, pdf = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
out = root / 'public' / 'cases' / case_id
out.mkdir(parents=True, exist_ok=True)
for old in out.glob('*.webp'):
    old.unlink()
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(['pdftoppm', '-png', '-scale-to-x', '1920', '-scale-to-y', '-1', str(pdf), f'{tmp}/p'], check=True)
    pngs = sorted(pathlib.Path(tmp).glob('p-*.png'), key=lambda p: int(p.stem.split('-')[1]))
    w = h = 0
    for i, png in enumerate(pngs, 1):
        im = Image.open(png).convert('RGB')
        w, h = im.size
        im.save(out / f'{i:02d}-1920.webp', 'WEBP', quality=80, method=6)
        im.resize((960, round(960 * h / w)), Image.LANCZOS).save(out / f'{i:02d}-960.webp', 'WEBP', quality=80, method=6)
data_file = root / 'src' / 'data' / 'cases.json'
data = json.loads(data_file.read_text()) if data_file.exists() else {}
data.setdefault(case_id, {}).update({'pages': len(pngs), 'ratio': round(w / h, 4)})
data_file.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
print(f'{case_id}: {len(pngs)} páginas, proporção {w}x{h}')
