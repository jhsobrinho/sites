# Reverte dupla codificacao (UTF-8 lido como cp1252/.NET e regravado como UTF-8).
# .NET cp1252 mapeia bytes indefinidos (81,8D,8F,90,9D) p/ mesmo codepoint —
# por isso usamos tabela propria byte<->char em vez do codec cp1252 do Python.
import os, re

ROOTS = [
    r'F:\projetos_novos\sites\algoritmovivo\public',
    r'F:\projetos_novos\sites\mavix\public',
]
EXTS = {'.html', '.xml', '.txt', '.js', '.css', '.json', '.md', '.svg', '.webmanifest'}

# byte -> char que o decodificador cp1252 do .NET produz
BYTE2CHAR = {}
for b in range(256):
    try:
        BYTE2CHAR[b] = bytes([b]).decode('cp1252')
    except UnicodeDecodeError:
        BYTE2CHAR[b] = chr(b)  # slots indefinidos viram U+0081, 8D, 8F, 90, 9D
CHAR2BYTE = {v: k for k, v in BYTE2CHAR.items()}

# chars possiveis num run de mojibake = todos os valores de BYTE2CHAR >= 0x80
MOJI_CHARS = ''.join(sorted({c for c in CHAR2BYTE if ord(c) >= 0x80}))
RUN = re.compile('[' + re.escape(MOJI_CHARS) + ']{2,}')


def fix_run(m):
    s = m.group(0)
    try:
        raw = bytes(CHAR2BYTE[c] for c in s)
        return raw.decode('utf-8')
    except (KeyError, UnicodeDecodeError):
        return s


def fix_text(text):
    for _ in range(4):  # multi-pass p/ tripla codificacao
        new = RUN.sub(fix_run, text)
        if new == text:
            break
        text = new
    return text


changed = []
skipped = []
for root in ROOTS:
    for dirpath, _, files in os.walk(root):
        for name in files:
            if os.path.splitext(name)[1].lower() not in EXTS:
                continue
            p = os.path.join(dirpath, name)
            raw = open(p, 'rb').read()
            try:
                text = raw.decode('utf-8')
            except UnicodeDecodeError:
                skipped.append(p)
                continue
            fixed = fix_text(text)
            if fixed != text:
                open(p, 'wb').write(fixed.encode('utf-8'))
                changed.append(p)

print('CORRIGIDOS (%d)' % len(changed))
for p in changed:
    print(' ', p)
if skipped:
    print('IGNORADOS:', skipped)
