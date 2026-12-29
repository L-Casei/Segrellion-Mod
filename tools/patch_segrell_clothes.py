#!/usr/bin/env python3
"""Build a local, last-in-playset Plate of Segrell compatibility mod.

Run from this checkout with Python 3.9+ after launching CK3 with the desired
playset. Pass the CK3 documents folder if it is not detected. --stock builds
from this checkout alone. Extract the output in the CK3 documents 'mod' folder.
Resolves the four clothes and legwear catalogues at their standard paths.
Install the .mod and folder together, after Segrellion and clothing mods.
Regenerate when changing the playset. Remove the previous generated patch
folder before extracting a new one, as unchanged catalogues are omitted.

    python tools/patch_segrell_clothes.py
    python tools/patch_segrell_clothes.py "D:/CK3 Documents" --output local.zip
    python tools/patch_segrell_clothes.py --stock
No edits to game files, installed mods, saves or the launcher database.
"""
import argparse
import json
import re
from pathlib import Path
from zipfile import BadZipFile, ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
GENE = 'common/genes/05_genes_special_accessories_clothes.txt'
MENU = 'gfx/portraits/portrait_modifiers/00_custom_clothes.txt'
LEG_GENE = 'common/genes/07_genes_special_accessories_misc.txt'
LEG_MENU = 'gfx/portraits/portrait_modifiers/00_custom_legwear.txt'
CATALOGUES = (GENE, MENU, LEG_GENE, LEG_MENU)
AUTO = 'gfx/portraits/portrait_modifiers/zz_iaf_segrell_plate.txt'
ACC = 'gfx/portraits/accessories/iaf_segrell_plate.txt'
KEY = 'iaf_plate_segrell_v1'
ITEM = 'male_clothes_segrell_v1'
VARIANTS = ((KEY, ITEM), ('iaf_plate_segrell_v2', 'male_clothes_segrell_v2'))
LEG_VARIANTS = (('iaf_segrell_greaves_v1', 'male_legwear_segrell_v1'),
                ('iaf_segrell_greaves_v2', 'male_legwear_segrell_v2'))
PATCH = 'iaf_plate_compat'
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|#[^\n]*|[{}=]|[^\s{}=#"]+')


def blocks(text, path):
    """Return all blocks at an exact path, ignoring comments and quoted braces."""
    ts = [m for m in TOKEN.finditer(text) if not m[0].startswith('#')]
    stack, result = [], []
    for i, t in enumerate(ts):
        if t[0] == '{':
            name = ts[i-2][0] if i >= 2 and ts[i-1][0] == '=' else None
            stack.append((name, i))
        elif t[0] == '}':
            if not stack:
                raise ValueError('Llave de cierre inesperada')
            if tuple(k for k, _ in stack) == path:
                j = stack[-1][1]
                result.append((ts[j-2].start(), t.start(), [x[0] for x in ts[j+1:i]]))
            stack.pop()
    if stack:
        raise ValueError('Faltan llaves de cierre')
    return result


def entries(text, key, template=KEY):
    is_gene = key in (GENE, LEG_GENE)
    slot = 'legwear' if key in (LEG_GENE, LEG_MENU) else 'clothes'
    path = ('special_genes', 'accessory_genes', slot) if is_gene else ('custom_' + slot,)
    parent = blocks(text, path)
    if len(parent) != 1:
        raise ValueError(f'No hay un único bloque {path[-1]} en {key}')
    _, end, tokens = parent[0]
    child = template if is_gene else 'add_accessory_modifiers'
    found = [b for b in blocks(text, path + (child,)) if is_gene or template in b[2]]
    if len(found) > 1:
        raise ValueError(f'Plantilla repetida en {key}')
    return end, tokens, found


def merge(text, key, stock):
    variants = LEG_VARIANTS if key in (LEG_GENE, LEG_MENU) else VARIANTS
    for template, _ in variants:
        text = merge_variant(text, key, stock, template)
    return text


def merge_variant(text, key, stock, template):
    end, tokens, found = entries(text, key, template)
    _, _, ref = entries(stock, key, template)
    (start, stop, expected), = ref
    snippet = stock[start:stop+1].replace('\r\n', '\n')
    if key in (GENE, LEG_GENE):
        indices = [int(tokens[i+2]) for i, v in enumerate(tokens) if v == 'index']
        required = 'agot_all_legwear' if key == LEG_GENE else 'agot_all_armors'
        if required not in tokens:
            raise ValueError('El catálogo de ropa no corresponde a AGOT')
        if found:
            actual = found[0][2]
            ix = actual[actual.index('index')+2]
            if indices.count(int(ix)) != 1:
                raise ValueError('El índice de la Plate está repetido')
            expected[expected.index('index')+2] = ix
        else:
            ix = next((i for i in range(238, 256) if i not in indices), None)
            if ix is None:
                raise ValueError('Sin índice libre entre 238 y 255. No se renumera la ropa.')
            snippet = re.sub(r'(index\s*=\s*)\d+', lambda m: m[1]+str(ix), snippet, count=1)
    if found:
        if found[0][2] != expected:
            raise ValueError(f'Definición de Segrell distinta en {key}. Revisar a mano.')
        return text
    nl = '\r\n' if '\r\n' in text else '\n'
    indent = '\t' * {GENE: 3, LEG_GENE: 2}.get(key, 1)
    line = text.rfind('\n', 0, end)+1
    pos = end if text[line:end].strip() else line
    return text[:pos] + nl + indent + snippet.replace('\n', nl) + nl + text[pos:]


def installed(home):
    playset = json.loads((home/'dlc_load.json').read_text(encoding='utf-8-sig'))
    winners = {}
    for number, rel in enumerate(playset['enabled_mods'], 1):
        if Path(rel).stem == PATCH:
            continue
        desc = (home/rel).read_text(encoding='utf-8-sig')
        fields = re.findall(r'(?m)^\s*(name|path|archive|replace_path)\s*=\s*"([^"]+)"', desc)
        data = dict(fields)
        label = f"{number}. {data.get('name', rel)} ({Path(rel).name})"
        location = data.get('path') or data.get('archive')
        if not location:
            raise ValueError(f'Falta la ruta de {label}')
        root = home/location
        if not root.exists():
            raise ValueError(f'Ruta inaccesible para {label}: {root}')
        archive = ZipFile(root) if root.is_file() else None
        try:
            for key in (*CATALOGUES, AUTO, ACC):
                for k, folder in fields:
                    if k == 'replace_path' and key.startswith(folder.rstrip('/')+'/'):
                        winners.pop(key, None)
                        print(label, 'replace_path', folder)
                if archive:
                    if key not in archive.namelist():
                        continue
                    raw = archive.read(key)
                else:
                    if not (root/key).is_file():
                        continue
                    raw = (root/key).read_bytes()
                winners[key] = label, raw.decode('utf-8-sig')
                print(label, '->', key)
        finally:
            if archive:
                archive.close()
    for key in (*CATALOGUES, AUTO, ACC):
        if key not in winners:
            raise ValueError(f'Falta {key} en la selección de mods')
        print('Último proveedor de', Path(key).name, '->', winners[key][0])
    if any(template not in winners[AUTO][1] or item not in winners[ACC][1]
           for template, item in VARIANTS + LEG_VARIANTS):
        raise ValueError('Actualiza y activa Segrellion antes de generar el parche')
    return {key: winners[key][1] for key in CATALOGUES}


def build(target, active):
    files = {}
    for key in CATALOGUES:
        stock = (ROOT/key).read_bytes().decode('utf-8-sig')
        original = active[key] if active is not None else stock
        updated = merge(original, key, stock)
        if merge(updated, key, stock) != updated:
            raise ValueError(f'Fallo de validación en {key}')
        if active is None or updated != original:
            files[key] = updated.encode('utf-8-sig')
            print('Incluir', key)
    if not files:
        print('Los catálogos ya incluyen las dos armaduras y sus grebas. No se ha generado otro parche.')
        return
    version = next(l for l in (ROOT/'descriptor.mod').read_text().splitlines()
                   if l.startswith('supported_version='))
    descriptor = ('version="1.0"\nname="IAF - Plate of Segrell Compatibility"\n'
                  'tags={ "Graphics" }\n' + version + '\n')
    if target.exists():
        raise ValueError(f'Ya existe {target}. Elige otra ruta con --output.')
    with ZipFile(target, 'x', ZIP_DEFLATED) as z:
        z.writestr(PATCH+'.mod', descriptor + f'path="mod/{PATCH}"\n')
        z.writestr(PATCH+'/descriptor.mod', descriptor)
        for key, raw in files.items():
            z.writestr(PATCH+'/'+key, raw)
    print('Extrae', target, 'en la carpeta mod de CK3 y activa el parche al final.')


def documents():
    home = Path.home()/'Documents'
    import sys
    if sys.platform == 'win32':
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r'Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders') as k:
            home = Path(winreg.QueryValueEx(k, 'Personal')[0])
    return home/'Paradox Interactive'/'Crusader Kings III'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, nargs='?')
    parser.add_argument('--stock', action='store_true')
    parser.add_argument('--output', type=Path, default=Path('Plate-Segrell-Compat.zip'))
    args = parser.parse_args()
    try:
        build(args.output, None if args.stock else installed(args.folder or documents()))
    except (OSError, ValueError, KeyError, IndexError, BadZipFile) as error:
        parser.exit(1, f'Error: {error}\n')
