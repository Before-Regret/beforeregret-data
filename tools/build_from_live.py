#!/usr/bin/env python3
"""Rebuild this repository from the live Before Regret study pages.

Everything under datasets/ is downloaded from https://www.beforeregret.com/research/ and its
/research/data/ files. The study descriptions in each README are copied from the study page's own
"Data at a glance" card, citation and data notes, not rewritten, so the repository says exactly what
the site says. Column summaries are computed from the CSV files themselves.

Usage:  python3 tools/build_from_live.py
Standard library only.
"""
import csv
import datetime
import hashlib
import html
import io
import json
import os
import re
import sys
import time
import urllib.request

BASE = 'https://www.beforeregret.com'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'beforeregret-data-build/1.0'}

# Study pages that publish data files. Two studies share one dataset; they get one folder.
STUDIES = [
    'outside-the-zone', 'risk-without-cover', 'risk-without-price', 'high-hazard-dams',
    'oldest-housing', 'permit-pulse', 'raise-or-remove', 'allegheny-storm-premium',
    'north-texas-roof-age', 'built-to-code', 'fema-aid-gap', 'mortgage-denied-collateral',
    'florida-flood-declaration', 'florida-flood-premiums',
]
FOLDER = {'allegheny-storm-premium': 'storm-and-premium', 'north-texas-roof-age': 'storm-and-premium'}
# Studies whose build pulled Census Bureau data through the Census Data API (the API's terms ask for a notice).
CENSUS_API = {'oldest-housing', 'mortgage-denied-collateral', 'florida-flood-premiums'}

FEMA_NOTICE = ("This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. "
               "The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the "
               "data have been retrieved from the Agency's website(s).")
CENSUS_NOTICE = 'This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.'
DATE_KEY = re.compile(r'fetched|generated|asof|snapshot|through|updated|vintage|period', re.I)


def get(url: str) -> bytes:
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                if r.status != 200:
                    raise RuntimeError(f'{url}: HTTP {r.status}')
                return r.read()
        except OSError:
            if attempt == 3:
                raise
            time.sleep(3 * (attempt + 1))


def text(fragment: str) -> str:
    t = re.sub(r'<br\s*/?>', ' ', fragment)
    t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def datasets_in(page: str):
    out = []

    def walk(o):
        if isinstance(o, dict):
            if o.get('@type') == 'Dataset':
                out.append(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
        try:
            walk(json.loads(m.group(1)))
        except json.JSONDecodeError:
            pass
    return out


def parse_study(slug: str) -> dict:
    page = get(f'{BASE}/research/{slug}/').decode('utf-8')
    main = [d for d in datasets_in(page) if d.get('distribution')]
    if len(main) != 1:
        raise RuntimeError(f'{slug}: expected one Dataset with files, found {len(main)}')
    ds = main[0]
    h1 = text(re.search(r'<h1[^>]*>(.*?)</h1>', page, re.S).group(1))
    card = re.search(r'<section class="rdata" id="data-at-a-glance">(.*?)</section>', page, re.S)
    if not card:
        raise RuntimeError(f'{slug}: no Data at a glance card')
    summary = text(re.search(r'<p>(.*?)</p>', card.group(1), re.S).group(1))
    fields = [(text(dt), text(dd)) for dt, dd in re.findall(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>', card.group(1), re.S)]
    cite = re.search(r'<div class="cite">(.*?)</div>', page, re.S)
    notes = []
    sect = re.search(r'<h3[^>]*>The data</h3>(.*?)(?=<h3)', page, re.S)
    if sect:
        for p in re.findall(r'<p[^>]*>(.*?)</p>', sect.group(1), re.S):
            if ' download>' in p or '/research/data/' in p:
                continue
            notes.append(text(p))
    links = sorted(set(re.findall(r'/research/data/([a-z0-9-]+\.(?:csv|json|png|svg))', page)))
    files = [u.split('/')[-1] for u in (x.get('contentUrl', '') for x in ds['distribution']) if u]
    files += [f for f in links if f.endswith(('.csv', '.json')) and not f.endswith('-lookup.json') and f not in files]
    charts = [f for f in links if f.endswith(('.png', '.svg'))]
    sources = []
    for s in ds.get('isBasedOn') or []:
        sources.append((s.get('name'), s.get('url')) if isinstance(s, dict) else (str(s), None))
    return {'slug': slug, 'title': h1, 'name': ds.get('name'), 'description': ds.get('description'),
            'license': ds.get('license'), 'temporal': ds.get('temporalCoverage'), 'summary': summary,
            'fields': fields, 'cite': text(cite.group(1)) if cite else None, 'notes': notes,
            'files': files, 'charts': charts, 'sources': sources}


def column_summary(raw: bytes):
    rows = list(csv.reader(io.StringIO(raw.decode('utf-8'))))
    head, body = rows[0], rows[1:]
    out = []
    for i, name in enumerate(head):
        vals = [r[i] if i < len(r) else '' for r in body]
        filled = [v for v in vals if v != '']
        if filled and all(re.fullmatch(r'-?\d+', v) for v in filled):
            kind = 'integer'
        elif filled and all(re.fullmatch(r'-?\d+(\.\d+)?', v) for v in filled):
            kind = 'decimal'
        elif filled and all(v in ('true', 'false') for v in filled):
            kind = 'true/false'
        else:
            kind = 'text'
        if kind == 'integer' and any(len(v) > 1 and v.startswith('0') for v in filled):
            kind = 'code (keep leading zeros)'
        out.append((name, kind, filled[0] if filled else '', len(vals) - len(filled)))
    return len(body), out


def json_dates(raw: bytes):
    try:
        d = json.loads(raw)
    except json.JSONDecodeError:
        return []
    if not isinstance(d, dict):
        return []
    return [(k, v) for k, v in d.items()
            if DATE_KEY.search(k) and isinstance(v, (str, int)) and len(str(v)) < 80]


def md_escape(v: str) -> str:
    return str(v).replace('|', '\\|')


def main():
    today = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
    groups: dict = {}
    for slug in STUDIES:
        s = parse_study(slug)
        groups.setdefault(FOLDER.get(slug, slug), []).append(s)
        print(f'  read {slug}: {len(s["files"])} files, {len(s["charts"])} charts')

    index_rows = []
    for folder, studies in groups.items():
        base = os.path.join(ROOT, 'datasets', folder)
        os.makedirs(os.path.join(base, 'data'), exist_ok=True)
        files = list(dict.fromkeys(f for s in studies for f in s['files']))
        charts = list(dict.fromkeys(f for s in studies for f in s['charts']))
        if charts:
            os.makedirs(os.path.join(base, 'charts'), exist_ok=True)
        file_rows, col_blocks, dates = [], [], []
        for f in files:
            raw = get(f'{BASE}/research/data/{f}')
            open(os.path.join(base, 'data', f), 'wb').write(raw)
            sha = hashlib.sha256(raw).hexdigest()
            if f.endswith('.csv'):
                n, cols = column_summary(raw)
                file_rows.append(f'| `data/{f}` | {n:,} rows | {len(raw):,} bytes | `{sha[:16]}` |')
                lines = [f'#### `{f}`', '', '| Column | Type | First value | Blank cells |', '|---|---|---|---|']
                lines += [f'| `{c}` | {k} | {md_escape(ex)} | {b:,} |' for c, k, ex, b in cols]
                col_blocks.append('\n'.join(lines))
            else:
                file_rows.append(f'| `data/{f}` | JSON | {len(raw):,} bytes | `{sha[:16]}` |')
                dates += [(f, k, v) for k, v in json_dates(raw)]
        for f in charts:
            open(os.path.join(base, 'charts', f), 'wb').write(get(f'{BASE}/research/data/{f}'))

        lead = studies[0]
        src_names = [n for s in studies for n, _ in s['sources']]
        uses_fema = any('OpenFEMA' in (n or '') for n in src_names)
        uses_census_api = any(s['slug'] in CENSUS_API for s in studies)
        out = [f'# {lead["name"]}', '']
        for s in studies:
            out += [f'From the Before Regret study **{s["title"]}**: {BASE}/research/{s["slug"]}/', '']
        out += [lead['summary'], '', '## Data at a glance (from the study page)', '']
        out += [f'- **{k}:** {v}' for k, v in lead['fields']]
        if len(studies) > 1:
            out += ['', 'The same files support both studies above; each page describes the part it uses.']
        out += ['', '## Files', '', '| File | Size | Bytes | SHA-256 (first 16) |', '|---|---|---|---|', *file_rows]
        if charts:
            out += ['', 'Charts from the study page, as published: ' + ', '.join(f'`charts/{c}`' for c in charts) + '.']
        notes = [n for s in studies for n in s['notes']]
        if notes:
            out += ['', '## Before you quote the files (from the study page)', '', *[n + '\n' for n in notes]]
        if dates:
            out += ['', '## Data dates recorded in the JSON files', '']
            out += [f'- `{f}` → `{k}`: {v}' for f, k, v in dates]
        out += ['', '## Sources', '']
        out += [f'- {n}' + (f' ({u})' if u else '') for n, u in dict.fromkeys((n, u) for s in studies for n, u in s['sources'])]
        if lead['temporal']:
            out += ['', f'Period covered (from the dataset record): {lead["temporal"]}']
        if col_blocks:
            out += ['', '## Columns', '',
                    'Types and blank counts are computed from the files. For what each column measures, see the '
                    'study page and its methods section.', '', *[b + '\n' for b in col_blocks]]
        out += ['', '## Cite', '']
        out += [f'> {s["cite"]}' for s in studies if s['cite']]
        out += ['', 'Licence: CC BY 4.0. Free to reuse with credit to Before Regret.']
        if uses_fema or uses_census_api:
            out += ['', '## Notices', '']
            if uses_fema:
                out += [FEMA_NOTICE, '']
            if uses_census_api:
                out += [CENSUS_NOTICE, '']
        open(os.path.join(base, 'README.md'), 'w').write('\n'.join(out).rstrip() + '\n')
        index_rows.append((folder, studies))
        print(f'  wrote datasets/{folder}/')

    rows = []
    for folder, studies in index_rows:
        titles = '<br>'.join(f'[{s["title"]}]({BASE}/research/{s["slug"]}/)' for s in studies)
        unit = dict(studies[0]['fields']).get('Unit of analysis', '')
        rows.append(f'| [`{folder}`]({folder}/) | {titles} | {md_escape(unit)} |')
    open(os.path.join(ROOT, 'datasets', 'INDEX.md'), 'w').write(
        f'# Datasets\n\nBuilt from the live site on {today} by `tools/build_from_live.py`.\n\n'
        '| Folder | Study | Unit of analysis |\n|---|---|---|\n' + '\n'.join(rows) + '\n')
    print(f'  wrote datasets/INDEX.md ({len(index_rows)} datasets)')


if __name__ == '__main__':
    sys.exit(main())
