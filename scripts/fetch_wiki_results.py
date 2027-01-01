#!/usr/bin/env python3
"""Fetch current-season league results grids from Wikipedia (CC BY-SA 4.0) and map
scores onto the OpenFootball fixtures. Wikipedia updates tables within hours of
matches; OpenFootball's current-season files can lag by months.
Usage: python3 scripts/fetch_wiki_results.py   (run after scripts/fetch-data.mjs)"""
import json, re, time, urllib.parse, urllib.request, unicodedata, pathlib, difflib
TODAY = time.strftime('%Y-%m-%d')
from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / 'data/generated/leagues.json'
LEAGUES = json.loads(DATA.read_text())
PAGES = {
    'premier-league': '2026–27 Premier League', 'championship': '2026–27 EFL Championship',
    'la-liga': '2026–27 La Liga', 'serie-a': '2026–27 Serie A', 'bundesliga': '2026–27 Bundesliga',
    'ligue-1': '2026–27 Ligue 1', 'eredivisie': '2026–27 Eredivisie', 'primeira-liga': '2026–27 Primeira Liga',
}
UA = 'GoalMetricsBot/1.0 (https://goalmetrics.net; personal non-commercial football website; daily table refresh)'

def norm(s: str) -> str:
    s = unicodedata.normalize('NFD', str(s))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    s = s.replace('&', ' and ')
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'\b([a-z]) ([a-z]) ([a-z])\b', r'\1\2\3', s)
    s = re.sub(r'\b([a-z]) ([a-z])\b', r'\1\2', s)
    return s

SUFFIX = re.compile(r'\b(fc|afc|cf|sc|ssc|ac|as|ss|club|clube|calcio|sad|cp|1h|1899|1907|1913|1909|04|05|07|98|1963|gd|cd|sd|cs|ud|us|sv|ca|rc|ogc|65|sbv|bv|fk|nk|kk)\b')
def core(s: str) -> str:
    n = norm(s)
    n = SUFFIX.sub(' ', n)
    n = re.sub(r'\b(de futbol|futbol club|de futbol|balompie|de madrid|de la coruna|de gijon|de vigo|sad|the)\b', ' ', n)
    return re.sub(r'\s+', ' ', n).strip()

ALIASES = {
    'deportivo alaves': 'alaves', 'athletic bilbao': 'athletic club', 'athletic club': 'athletic club',
    'atletico madrid': 'atletico madrid', 'club atletico de madrid': 'atletico madrid', 'real betis': 'real betis',
    'celta vigo': 'celta vigo', 'deportivo la coruna': 'deportivo la coruna', 'reale deportivo la coruna': 'deportivo la coruna',
    'real espanyol de barcelona': 'espanyol', 'espanyol': 'espanyol', 'real espanyol': 'espanyol', 'getafe': 'getafe',
    'levante': 'levante', 'mallorca': 'mallorca', 'real mallorca': 'mallorca', 'osasuna': 'osasuna', 'real osasuna': 'osasuna',
    'elche': 'elche', 'barcelona': 'fc barcelona', 'real madrid': 'real madrid', 'real racing de santander': 'racing santander',
    'rayo vallecano': 'rayo vallecano', 'rayo vallecano de madrid': 'rayo vallecano', 'real oviedo': 'real oviedo', 'sevilla': 'sevilla',
    'valencia': 'valencia', 'villarreal': 'villarreal', 'girona': 'girona', 'las palmas': 'las palmas', 'union deportiva las palmas': 'las palmas',
    'alaves': 'alaves', 'real sociedad': 'real sociedad de futbol', 'real valladolid': 'real valladolid',
    'arsenal': 'arsenal', 'aston villa': 'aston villa', 'afc bournemouth': 'afc bournemouth', 'bournemouth': 'afc bournemouth',
    'brentford': 'brentford', 'brighton and hove albion': 'brighton and hove albion', 'chelsea': 'chelsea', 'coventry city': 'coventry city',
    'crystal palace': 'crystal palace', 'everton': 'everton', 'fulham': 'fulham', 'hull city': 'hull city', 'ipswich town': 'ipswich town',
    'leeds united': 'leeds united', 'liverpool': 'liverpool', 'manchester city': 'manchester city', 'manchester united': 'manchester united',
    'newcastle united': 'newcastle united', 'nottingham forest': 'nottingham forest', 'sunderland': 'sunderland', 'tottenham hotspur': 'tottenham hotspur',
    'west ham united': 'west ham united', 'wolverhampton wanderers': 'wolverhampton wanderers', 'burnley': 'burnley', 'wrexham': 'wrexham',
    'blackburn rovers': 'blackburn rovers', 'west bromwich albion': 'west bromwich albion', 'preston north end': 'preston north end',
    'derby county': 'derby county', 'sheffield united': 'sheffield united', 'swansea city': 'swansea city', 'queens park rangers': 'queens park rangers',
    'watford': 'watford', 'norwich city': 'norwich city', 'charlton athletic': 'charlton athletic', 'lincoln city': 'lincoln city',
    'birmingham city': 'birmingham city', 'cardiff city': 'cardiff city', 'middlesbrough': 'middlesbrough', 'bolton wanderers': 'bolton wanderers',
    'bristol city': 'bristol city', 'stoke city': 'stoke city', 'millwall': 'millwall', 'portsmouth': 'portsmouth', 'southampton': 'southampton',
    'st mirren': 'st mirren', 'atalanta': 'atalanta', 'bologna': 'bologna', 'cagliari': 'cagliari', 'como': 'como', 'fiorentina': 'fiorentina',
    'frosinone': 'frosinone', 'genoa': 'genoa', 'inter milan': 'inter milan', 'internazionale': 'inter milan', 'juventus': 'juventus', 'lazio': 'lazio',
    'lecce': 'lecce', 'milan': 'milan', 'napoli': 'napoli', 'parma': 'parma', 'pisa': 'pisa', 'roma': 'roma', 'sassuolo': 'sassuolo',
    'torino': 'torino', 'udinese': 'udinese', 'verona': 'verona', 'venezia': 'venezia', 'monza': 'monza', 'cremonese': 'cremonese', 'empoli': 'empoli',
    'bayern munich': 'bayern munich', 'borussia dortmund': 'borussia dortmund', 'bayer leverkusen': 'bayer leverkusen', 'rb leipzig': 'rb leipzig',
    'eintracht frankfurt': 'eintracht frankfurt', 'vfb stuttgart': 'vfb stuttgart', 'sc freiburg': 'sc freiburg', 'tsg hoffenheim': 'tsg hoffenheim',
    'werder bremen': 'werder bremen', 'union berlin': 'union berlin', 'mainz 05': 'mainz 05', 'fc mainz 05': 'mainz 05', 'augsburg': 'fc augsburg',
    'fc augsburg': 'fc augsburg', 'wolfsburg': 'vfl wolfsburg', 'vfl wolfsburg': 'vfl wolfsburg', 'st pauli': 'fc st pauli', 'fc st pauli': 'fc st pauli',
    '1 koln': '1 fc koln', 'fc koln': '1 fc koln', 'koln': '1 fc koln', 'cologne': '1 fc koln', '1 fc koln': '1 fc koln',
    'borussia monchengladbach': 'borussia monchengladbach', 'holstein kiel': 'holstein kiel', 'heidenheim': '1 fc heidenheim', '1 fc heidenheim': '1 fc heidenheim',
    'darmstadt 98': 'darmstadt 98', 'sv darmstadt 98': 'darmstadt 98', 'paderborn 07': 'sc paderborn 07', 'sc paderborn 07': 'sc paderborn 07',
    'paris saint germain': 'paris saint germain', 'marseille': 'olympique de marseille', 'lyon': 'olympique lyonnais', 'monaco': 'as monaco',
    'lille': 'lille osc', 'nice': 'ogc nice', 'lens': 'rc lens', 'strasbourg': 'rc strasbourg alsace', 'rennes': 'stade rennais', 'brest': 'stade brestois',
    'nantes': 'fc nantes', 'toulouse': 'toulouse', 'le havre': 'le havre', 'angers': 'angers sco', 'auxerre': 'aj auxerre', 'metz': 'fc metz',
    'reims': 'stade de reims', 'saint etienne': 'as saint etienne', 'lorient': 'fc lorient', 'montpellier': 'montpellier hsc', 'clermont foot': 'clermont foot',
    'bordeaux': 'fc girondins de bordeaux', 'psg': 'paris saint germain', 'olympique de marseille': 'olympique de marseille',
    'ajax': 'ajax', 'az': 'az', 'psv': 'psv', 'feyenoord': 'feyenoord', 'twente': 'fc twente', 'utrecht': 'fc utrecht', 'sparta rotterdam': 'sparta rotterdam',
    'go ahead eagles': 'go ahead eagles', 'nec': 'nec nijmegen', 'nec nijmegen': 'nec nijmegen', 'heerenveen': 'sc heerenveen', 'pec zwolle': 'pec zwolle',
    'fortuna sittard': 'fortuna sittard', 'nac breda': 'nac breda', 'heracles': 'heracles', 'groningen': 'fc groningen', 'excelsior': 'excelsior',
    'ado den haag': 'ado den haag', 'cambuur': 'cambuur', 'telstar': 'telstar', 'emmen': 'fc emmen', 'willem ii': 'willem ii', 'almere city': 'almere city',
    'rvv go ahead eagles': 'go ahead eagles', 'vitesse': 'vitesse', 'vitesse arnhem': 'vitesse', 'az alkmaar': 'az', 'psv eindhoven': 'psv',
    'feyenoord rotterdam': 'feyenoord', 'sporting cp': 'sporting cp', 'sporting': 'sporting cp', 'benfica': 'sport lisboa e benfica', 'fc porto': 'fc porto',
    'porto': 'fc porto', 'braga': 'sc braga', 'sc braga': 'sc braga', 'vitoria guimaraes': 'vitoria guimaraes', 'boavista': 'boavista', 'rio ave': 'rio ave',
    'gil vicente': 'gil vicente', 'famalicao': 'famalicao', 'estoril praia': 'estoril', 'estoril': 'estoril', 'casa pia': 'casa pia', 'avs': 'avs',
    'tondela': 'tondela', 'nacional': 'nacional', 'santa clara': 'santa clara', 'moreirense': 'moreirense', 'arouca': 'arouca', 'chaves': 'gd chaves',
    'gd chaves': 'gd chaves', 'academico de viseu': 'academico de viseu', 'alverca': 'alverca', 'fc arouca': 'arouca', 'cf estrela da amadora': 'estrela amadora',
    'estrela da amadora': 'estrela amadora', 'estrela amadora': 'estrela amadora', 'fc famalicao': 'famalicao', 'cd nacional': 'nacional',
}
def key(s: str) -> str:
    n = norm(s); c = core(s)
    return ALIASES.get(c, ALIASES.get(n, c))

SCORE = re.compile(r'^(\d+)\s*[–-]\s*(\d+)')

def get_soup(title: str):
    url = 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'))
    for attempt in range(3):
        try:
            html = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=40).read()
            try:
                return BeautifulSoup(html, 'lxml')
            except Exception:
                return BeautifulSoup(html, 'html.parser')
        except Exception as e:
            print('  retry', e); time.sleep(3)
    return None

def parse_grid(soup):
    for t in soup.select('table.wikitable'):
        first = t.find('tr')
        if not first: continue
        heads = first.find_all('th')
        if len(heads) < 10 or 'home' not in heads[0].get_text(strip=True).lower()[:12]:
            continue
        cols = []
        for th in heads[1:]:
            a = th.find('a')
            cols.append(a.get('title') if a else th.get_text(strip=True))
        results = {}
        for tr in t.find_all('tr')[1:]:
            cells = tr.find_all(['td', 'th'])
            if len(cells) < 2: continue
            a = cells[0].find('a')
            home = a.get('title') if a else cells[0].get_text(strip=True)
            idx = 0
            for c in cells[1:]:
                span = int(c.get('colspan', 1) or 1)
                text = c.get_text(' ', strip=True).replace('\xa0', ' ')
                m = SCORE.match(text) or SCORE.search(' ' + text)
                if m and idx < len(cols):
                    results[(norm(home), norm(cols[idx]))] = (int(m.group(1)), int(m.group(2)))
                idx += span
        if results:
            return results
    return None


def map_teams(lg, grid):
    of_names = sorted({m['team1'] for m in lg['matches']} | {m['team2'] for m in lg['matches']})
    of_core = {t: core(t) for t in of_names}
    wiki_names = sorted({h for h, a in grid} | {a for h, a in grid})
    mapping = {}
    for w in wiki_names:
        wk = key(w)
        direct = [t for t in of_names if key(t) == wk]
        if direct:
            mapping[w] = direct[0]; continue
        best = difflib.get_close_matches(wk, [of_core[t] for t in of_names], n=1, cutoff=0.82)
        if best:
            mapping[w] = [t for t in of_names if of_core[t] == best[0]][0]
        else:
            mapping[w] = None
    return mapping

def build_table(matches):
    rows = {}
    for m in sorted([x for x in matches if x.get('score')], key=lambda m: m['date']):
        hg, ag = m['score']['ft']
        for t, gf, ga in ((m['team1'], hg, ag), (m['team2'], ag, hg)):
            r = rows.setdefault(t, dict(team=t, played=0, won=0, drawn=0, lost=0, gf=0, ga=0, gd=0, points=0, form=[]))
            r['played'] += 1; r['gf'] += gf; r['ga'] += ga
        h = rows[m['team1']]; a = rows[m['team2']]
        if hg > ag: h['won'] += 1; a['lost'] += 1; h['points'] += 3; h['form'].append('W'); a['form'].append('L')
        elif hg < ag: a['won'] += 1; h['lost'] += 1; a['points'] += 3; a['form'].append('W'); h['form'].append('L')
        else: h['drawn'] += 1; a['drawn'] += 1; h['points'] += 1; a['points'] += 1; h['form'].append('D'); a['form'].append('D')
    table = list(rows.values())
    for r in table: r['gd'] = r['gf'] - r['ga']; r['form'] = ''.join(r['form'][-5:])
    table.sort(key=lambda r: (-r['points'], -r['gd'], -r['gf'], r['team']))
    return table

if __name__ == '__main__':
    for lg in LEAGUES['leagues']:
        lid = lg['id']; title = PAGES.get(lid)
        if not title: continue
        soup = get_soup(title)
        if soup is None: print(lid, 'fetch failed'); continue
        grid = parse_grid(soup)
        if not grid: print(lid, 'no grid'); continue
        mp = map_teams(lg, grid)
        wiki_keys = {}
        for (h, a), v in grid.items():
            th, ta = mp.get(h), mp.get(a)
            if th and ta:
                wiki_keys[(th, ta)] = v
        matched = 0
        for m in lg['matches']:
            k = (m['team1'], m['team2'])
            if k in wiki_keys and not m.get('score') and m['date'] <= TODAY:
                hs, as_ = wiki_keys[k]
                m['score'] = {'ht': None, 'ft': [hs, as_]}
                m['source'] = 'wikipedia'
                matched += 1
        unmatched = [w for w, t in mp.items() if t is None]
        if lid == 'bundesliga':
            print('  map:', {w: t for w, t in mp.items()})
        lg['table'] = build_table(lg['matches'])
        last = max((m['date'] for m in lg['matches'] if m.get('score')), default='')
        played = sum(1 for m in lg['matches'] if m.get('score'))
        print(f"{lid}: wiki {len(grid)} | mapped {len(wiki_keys)} | matched {matched} | played {played} | latest {last} | leader {lg['table'][0]['team']} {lg['table'][0]['points']} | unmapped {unmatched[:8]}")
        time.sleep(1)
    LEAGUES['resultsThrough'] = max((max((m['date'] for m in lg['matches'] if m.get('score')), default='') for lg in LEAGUES['leagues']), default='')
    LEAGUES['sources'] = {'fixtures': 'OpenFootball (public domain)', 'results': 'OpenFootball and Wikipedia results grids (CC BY-SA 4.0)'}
    DATA.write_text(json.dumps(LEAGUES, ensure_ascii=False))
    print('results through', LEAGUES['resultsThrough'])
