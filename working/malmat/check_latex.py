import re

path = '/home/fish/Documents/mathfuck/syncing/Малый Матфак/Лекция 1 01.06.26.md'
with open(path, 'r', encoding='utf-8') as f:
    text_full = f.read()

cyrillic_pattern = re.compile(r'[\u0400-\u04FF]')

display_blocks = re.findall(r'\$\$(.*?)\$\$', text_full, re.DOTALL)
inline_text = re.sub(r'\$\$(.*?)\$\$', '', text_full, flags=re.DOTALL)
inline_blocks = re.findall(r'\$(.*?)\$', inline_text, re.DOTALL)

errors = []
for b in display_blocks + inline_blocks:
    cleaned = b
    while re.search(r'\\text\{[^}]*\}', cleaned):
        cleaned = re.sub(r'\\text\{[^}]*\}', '', cleaned)
    match = cyrillic_pattern.search(cleaned)
    if match:
        errors.append((match.group(), b.strip()))

if errors:
    print(f"WARNING: {len(errors)} unescaped Cyrillic found in math mode:")
    for char, b in errors:
        print(f"Char [{char}] in: {b}")
else:
    print("LaTeX verification: 100% CLEAN! No unescaped Cyrillic found in math mode.")
