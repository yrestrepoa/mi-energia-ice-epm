"""Regenera index.html con los resultados del notebook: python app/build.py"""
from pathlib import Path
root=Path(__file__).resolve().parent.parent
t=(root/'app/app_template.html').read_text(encoding='utf-8')
d=(root/'resultados/ice_data.json').read_text(encoding='utf-8')
(root/'index.html').write_text(t.replace('__DATA__',d),encoding='utf-8')
print('index.html actualizado')
