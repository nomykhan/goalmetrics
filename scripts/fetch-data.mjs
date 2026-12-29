// Fetches free public football data and writes compact JSON for the static site.
// Sources: OpenFootball football.json (public domain) and the Kaggle
// international football results dataset mirrored on GitHub (CC0).
import { writeFile, mkdir, readFile } from 'node:fs/promises';

const OF = 'https://raw.githubusercontent.com/openfootball/football.json/master';
const INTL = 'https://raw.githubusercontent.com/martj42/international_results/master';
const OUT = new URL('../data/generated/', import.meta.url);
await mkdir(OUT, { recursive: true });

const SEASON = process.env.SEASON || '2026-27';
const LEAGUES = [
  { id: 'premier-league', file: 'en.1', name: 'Premier League', country: 'England', tz: 'UK' },
  { id: 'championship', file: 'en.2', name: 'Championship', country: 'England', tz: 'UK' },
  { id: 'bundesliga', file: 'de.1', name: 'Bundesliga', country: 'Germany', tz: 'CET' },
  { id: 'la-liga', file: 'es.1', name: 'La Liga', country: 'Spain', tz: 'CET' },
  { id: 'ligue-1', file: 'fr.1', name: 'Ligue 1', country: 'France', tz: 'CET' },
  { id: 'serie-a', file: 'it.1', name: 'Serie A', country: 'Italy', tz: 'CET' },
  { id: 'eredivisie', file: 'nl.1', name: 'Eredivisie', country: 'Netherlands', tz: 'CET' },
  { id: 'primeira-liga', file: 'pt.1', name: 'Primeira Liga', country: 'Portugal', tz: 'WET' },
];
const HISTORY_SEASONS = [];
for (let y = 2010; y <= 2025; y++) HISTORY_SEASONS.push(`${y}-${String(y + 1).slice(2)}`);

const slug = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')
  .replace(/&/g, 'and').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

async function getJson(url) {
  for (let i = 0; i < 3; i++) {
    try {
      const r = await fetch(url);
      if (r.status === 404) return null;
      if (!r.ok) throw new Error(String(r.status));
      return await r.json();
    } catch (e) {
      if (i === 2) { console.warn('fetch failed', url, e.message); return null; }
      await new Promise((res) => setTimeout(res, 800));
    }
  }
}

function buildTable(matches) {
  const rows = new Map();
  const row = (t) => {
    if (!rows.has(t)) rows.set(t, { team: t, played: 0, won: 0, drawn: 0, lost: 0, gf: 0, ga: 0, gd: 0, points: 0, form: [] });
    return rows.get(t);
  };
  const played = matches.filter((m) => m.score && m.score.ft).sort((a, b) => (a.date < b.date ? -1 : 1));
  for (const m of played) {
    const [hg, ag] = m.score.ft;
    const h = row(m.team1); const a = row(m.team2);
    h.played++; a.played++; h.gf += hg; h.ga += ag; a.gf += ag; a.ga += hg;
    if (hg > ag) { h.won++; a.lost++; h.points += 3; h.form.push('W'); a.form.push('L'); }
    else if (hg < ag) { a.won++; h.lost++; a.points += 3; a.form.push('W'); h.form.push('L'); }
    else { h.drawn++; a.drawn++; h.points++; a.points++; h.form.push('D'); a.form.push('D'); }
  }
  const table = [...rows.values()].map((r) => ({ ...r, gd: r.gf - r.ga, form: r.form.slice(-5).join('') }));
  table.sort((x, y) => y.points - x.points || y.gd - x.gd || y.gf - x.gf || x.team.localeCompare(y.team));
  return table;
}

function buildScorers(matches) {
  const goals = new Map();
  for (const m of matches) {
    for (const side of ['goals1', 'goals2']) {
      const team = side === 'goals1' ? m.team1 : m.team2;
      for (const g of m[side] || []) {
        if (g.owngoal) continue;
        const key = `${g.name}|${team}`;
        const e = goals.get(key) || { player: g.name, team, goals: 0, penalties: 0, matches: new Set() };
        e.goals++; if (g.penalty) e.penalties++; e.matches.add(m.id);
        goals.set(key, e);
      }
    }
  }
  return [...goals.values()].map((e) => ({ ...e, matches: e.matches.size }))
    .sort((a, b) => b.goals - a.goals || a.player.localeCompare(b.player)).slice(0, 30);
}

function normalizeLeague(def, season, data) {
  if (!data || !Array.isArray(data.matches)) return null;
  const matches = data.matches.map((m) => ({
    id: `${season}-${def.id}-${m.date}-${slug(m.team1)}-${slug(m.team2)}`,
    date: m.date, time: m.time || '', round: m.round || '',
    team1: m.team1, team2: m.team2,
    score: m.score && m.score.ft ? m.score : null,
    goals1: m.goals1 || [], goals2: m.goals2 || [],
  }));
  return {
    ...def, season,
    title: data.name || `${def.name} ${season}`,
    matches,
    table: buildTable(matches),
    scorers: buildScorers(matches),
  };
}

// Current season leagues
const leagues = [];
const teamLeague = {};
for (const def of LEAGUES) {
  const data = await getJson(`${OF}/${SEASON}/${def.file}.json`);
  const lg = normalizeLeague(def, SEASON, data);
  if (!lg) { console.warn('missing', def.id); continue; }
  leagues.push(lg);
  for (const t of lg.table) teamLeague[t.team] = lg.id;
}
console.log('leagues', leagues.length, 'matches', leagues.reduce((n, l) => n + l.matches.length, 0));

// Champions history from previous seasons
const champions = {};
const history = [];
for (const season of HISTORY_SEASONS) {
  await Promise.all(LEAGUES.map(async (def) => {
    const data = await getJson(`${OF}/${season}/${def.file}.json`);
    const lg = normalizeLeague(def, season, data);
    if (!lg || lg.table.length === 0) return;
    const playedAll = lg.matches.every((m) => m.score);
    const top = lg.table[0];
    (champions[def.id] ||= []).push({ season, champion: top.team, points: top.points, played: top.played, complete: playedAll });
    for (const m of lg.matches) if (m.score) history.push({ l: def.id, s: season, d: m.date, t1: m.team1, t2: m.team2, ft: m.score.ft });
  }));
  console.log('history', season);
}

// International results (CC0)
const csv = await (await fetch(`${INTL}/results.csv`)).text();
const lines = csv.trim().split('\n');
const header = lines[0].split(',');
const idx = (c) => header.indexOf(c);
const intl = [];
for (const line of lines.slice(1)) {
  const p = line.split(',');
  intl.push({
    date: p[idx('date')], home: p[idx('home_team')], away: p[idx('away_team')],
    hs: +p[idx('home_score')], as: +p[idx('away_score')],
    tournament: p[idx('tournament')], city: p[idx('city')], country: p[idx('country')],
    neutral: p[idx('neutral')] === 'TRUE',
  });
}
const lastDate = intl[intl.length - 1].date;
const recent = intl.filter((m) => m.tournament !== 'Friendly' || m.date >= '2025-06-01').slice(-300).reverse();
const KEEP = /FIFA World Cup|European Championship|Copa Am|African Cup of Nations|Asian Cup|Confederations Cup|Friendly/;
const biggest = [...intl].filter((m) => KEEP.test(m.tournament)).sort((a, b) => {
  const d = Math.abs(b.hs - b.as) - Math.abs(a.hs - a.as);
  return d || (b.hs + b.as) - (a.hs + a.as);
}).slice(0, 25);
const tournaments = [...new Set(intl.map((m) => m.tournament))];

await writeFile(new URL('leagues.json', OUT), JSON.stringify({ season: SEASON, leagues, champions, teamLeague, history }));
await writeFile(new URL('international.json', OUT), JSON.stringify({ lastDate, total: intl.length, recent, biggest, tournaments }));
console.log('done', { lastDate, total: intl.length });
