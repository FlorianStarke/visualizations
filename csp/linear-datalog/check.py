"""Keep the paper and this website in step.

    python3 check.py paper.tex paper.aux

1. Lists every \\webmark{label} in the paper that has no page here.
2. Lists every page here whose label is missing in the paper.
3. Writes the current numbers of the statements (from the .aux file) into index.html.
"""
import json, pathlib, re, sys

tex, aux = (pathlib.Path(p).read_text(encoding='utf-8') for p in sys.argv[1:3])
page = pathlib.Path(__file__).with_name('index.html')
html = page.read_text(encoding='utf-8')
pages = {i.replace('-', ':', 1) for i in re.findall(r"^(?:add|cite|plan)\('([a-z]+-[a-z-]+)'", html, re.M)}
body = re.sub(r'\\newcommand\{\\webmark\}.*', '', tex)
marks = set(re.findall(r'\\webmark\{([^}#]+)\}', body))
numbers = dict(re.findall(r'newlabel\{((?:th|lem|cor|prop|def|sec):[^}]*)\}\{\{([^}]*)\}', aux))

for m in sorted(marks - pages): print('no page for the mark', m)
for p in sorted(pages - set(numbers)): print('label not in the paper:', p)
for p in sorted(pages - marks): print('page without a mark in the paper:', p)
new = re.sub(r'const NUM = \{.*?\};', lambda _: 'const NUM = ' + json.dumps(numbers) + ';', html, count=1)
if new != html: page.write_text(new, encoding='utf-8')
print(len(marks & pages), 'links checked, numbers', 'updated' if new != html else 'unchanged')
