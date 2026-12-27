"""Looks up every formation of forces.txt in the articles named beside it, and writes forces.json for table.mjs.

    python3 -I tools/forces/check.py <folder with the articles as wikitext, Title_with_underscores.txt>

A formation that its articles do not name counts as our estimate ('e'), whatever the list says. Prints those."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COMMON = set('infantry division the of part brigade and with other regiment battalion army corps battalions divisions three half two five from group rifle troops guards units weak remnants'.split())


def clean(s):
    s = re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->', '', s, flags=re.S)
    s = re.sub(r'\{\{(?:nowrap|flag|flagcountry|convert|circa|c\.)\|([^{}|]*)[^{}]*\}\}', r'\1', s, flags=re.I)
    s = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', s)
    return re.sub(r"<[^>]+>|'''?|\{\{|\}\}|&nbsp;", ' ', s).lower()


def article(title, seen={}):
    if title not in seen:
        path = os.path.join(sys.argv[1], re.sub(r'\W', '_', title) + '.txt')
        seen[title] = clean(open(path).read()) if os.path.exists(path) else ''
    return seen[title]


def named(name, text):
    key = re.sub(r'\(.*?\)', '', name.split(',')[0]).lower()
    m = re.match(r'(\d+)(?:st|nd|rd|th) (.*)', key)
    if m:  # "the 14th, 17th and 25th Infantry Divisions" names the 17th too
        words = re.findall(r'\w+', m[2])
        first = words[0] if words else ''
        return re.search(rf'\b{m[1]}(?:st|nd|rd|th|d|\.)?(?:[\s\-–,]+(?:and |\d+\w*[ ,]+|\w+[ \-–]+){{0,3}}?){re.escape(first[:6])}', text)
    words = [w for w in re.findall(r'\w+', key) if w not in COMMON and len(w) > 3]
    return all(w[:6] in text for w in words)


out, battle, bad = {}, None, []
for line in open(os.path.join(HERE, 'forces.txt')):
    line = line.strip()
    if not line or line[0] == '#':
        continue
    side = re.match(r'([AG]): (.*)', line)
    if not side:
        battle, titles = line.split(' | ')
        titles = titles.split('; ')
        have = [t for t in titles if len(article(t)) > 500]
        if len(have) < len(titles):
            print('no article:', battle, [t for t in titles if t not in have])
        out[battle], text = {'src': have, 'A': [], 'G': []}, ' '.join(map(article, have))
        continue
    for item in side[2].split('; '):
        name, n = item.rsplit('=', 1)
        flag, n = (n[-1], n[:-1]) if n[-1] in 'se' else ('d', n)
        if float(n) == 0:
            continue
        if flag != 'e' and not named(name, text):
            flag = 'e'
            bad.append(f'{battle}: {name}')
        out[battle][side[1]].append([name, float(n) if '.' in n else int(n), flag])
print('not named in the articles:', '; '.join(bad))
open(os.path.join(HERE, 'forces.json'), 'w').write('{\n' + ',\n'.join(json.dumps(k) + ': ' + json.dumps(v, ensure_ascii=False) for k, v in out.items()) + '\n}\n')
