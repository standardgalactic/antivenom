#!/usr/bin/env python3
"""Reads verification/theorem-registry.tsv, checks that the dependency graph is
acyclic and that every dependency and label exists, and writes dependencies.tex."""
import csv, glob, re, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
rows = list(csv.DictReader(open('verification/theorem-registry.tsv'), delimiter='\t'))
ids = {r['id']: r for r in rows}
labels = set()
for f in glob.glob('chapters/*.tex') + glob.glob('appendices/*.tex'):
    labels.update(re.findall(r'\\label\{([^}]+)\}', open(f).read()))
errors = []
for r in rows:
    if r['label'] not in labels:
        errors.append('missing label %s for %s' % (r['label'], r['id']))
    for d in filter(None, r['depends_on'].split(',')):
        if d not in ids:
            errors.append('%s depends on unknown %s' % (r['id'], d))
# cycle check by depth-first search
state = {}
def visit(n, path):
    if state.get(n) == 1:
        errors.append('cycle: ' + ' -> '.join(path + [n])); return
    if state.get(n) == 2: return
    state[n] = 1
    for d in filter(None, ids[n]['depends_on'].split(',')):
        if d in ids: visit(d, path + [n])
    state[n] = 2
for n in ids: visit(n, [])
if errors:
    print('\n'.join(errors)); sys.exit(1)
out = [r'\begin{longtable}{@{}p{0.32\textwidth}p{0.16\textwidth}p{0.26\textwidth}p{0.13\textwidth}@{}}',
       r'\toprule Result & Kind & Depends on & Status\\ \midrule \endhead']
for r in rows:
    deps = ', '.join(r'\cref{%s}' % ids[d]['label'] for d in filter(None, r['depends_on'].split(','))) or 'none'
    out.append(r'\cref{%s} & %s & %s & %s\\' % (r['label'], r['kind'].capitalize(), deps, r['status']))
out += [r'\bottomrule', r'\end{longtable}']
open('dependencies.tex', 'w').write('\n'.join(out) + '\n')
print('registry ok: %d results, acyclic' % len(rows))
