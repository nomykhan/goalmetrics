import leaguesData from '../../data/generated/leagues.json';
import intlData from '../../data/generated/international.json';
import tournaments from '../../data/curated/tournaments.json';
import players from '../../data/curated/players.json';
import clubs from '../../data/curated/clubs.json';
import facts from '../../data/curated/facts.json';
import onThisDay from '../../data/curated/on-this-day.json';
import articles from '../../data/curated/articles.json';
import quizzes from '../../data/curated/quizzes.json';
import lineups from '../../data/curated/lineups.json';

export const BRAND = {
  name: 'GoalMetrics',
  domain: 'goalmetrics.net',
  url: 'https://goalmetrics.net',
  tagline: 'Football scores, history and records',
  description: 'Free football website with verified scores, fixtures and league tables for Europe’s top leagues, plus World Cup history, legends, records, facts and quizzes.',
  founder: 'Muhammad Nouman',
};

export { tournaments, players, clubs, facts, onThisDay, articles, quizzes, lineups, intlData };
export const leagues = leaguesData.leagues as any[];
export const champions = leaguesData.champions as Record<string, any[]>;
export const teamLeague = leaguesData.teamLeague as Record<string, string>;
export const historyMatches = leaguesData.history as any[];
export const season = leaguesData.season;
export const intl = intlData as any;

export const allMatches = leagues.flatMap((l) =>
  l.matches.map((m: any) => ({ ...m, league: l.id, leagueName: l.name, country: l.country, tz: l.tz }))
);
export const playedMatches = allMatches.filter((m) => m.score);
export const upcomingMatches = allMatches.filter((m) => !m.score).sort((a, b) => (a.date + a.time).localeCompare(b.date + b.time));
export const latestResultDate: string = playedMatches.reduce((mx, m) => (m.date > mx ? m.date : mx), '');
export const nextMatchDate: string = upcomingMatches.length ? upcomingMatches[0].date : '';
export const buildTime = new Date();
export const buildStamp = buildTime.toISOString().slice(0, 16).replace('T', ' ') + ' UTC';
export const intlLastDate = intl.lastDate as string;

export const matchesByDate: Record<string, any[]> = {};
for (const m of allMatches) (matchesByDate[m.date] ||= []).push(m);
for (const d of Object.keys(matchesByDate)) {
  matchesByDate[d].sort((a, b) => (a.time || '').localeCompare(b.time || '') || a.leagueName.localeCompare(b.leagueName));
}
export const datesWithMatches = Object.keys(matchesByDate).sort();

export const leagueById: Record<string, any> = Object.fromEntries(leagues.map((l) => [l.id, l]));
export const matchById: Record<string, any> = Object.fromEntries(allMatches.map((m) => [m.id, m]));

export const matchWindowStart = (() => { const d = new Date(buildTime); d.setUTCDate(d.getUTCDate() - 10); return d.toISOString().slice(0, 10); })();
export const matchWindowEnd = (() => { const d = new Date(buildTime); d.setUTCDate(d.getUTCDate() + 10); return d.toISOString().slice(0, 10); })();

export function todayISO(): string { return new Date().toISOString().slice(0, 10); }
export function addDays(iso: string, n: number): string { const d = new Date(iso + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }
const DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
export function fmtDate(iso: string, withYear = true): string {
  if (!iso) return '';
  const d = new Date(iso + 'T12:00:00Z');
  return `${DAYS[d.getUTCDay()]} ${d.getUTCDate()} ${MONTHS[d.getUTCMonth()]}${withYear ? ' ' + d.getUTCFullYear() : ''}`;
}
export function fmtDateLong(iso: string): string {
  const d = new Date(iso + 'T12:00:00Z');
  return d.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
}
export function daysBetween(a: string, b: string): number { return Math.round((new Date(b + 'T12:00:00Z').getTime() - new Date(a + 'T12:00:00Z').getTime()) / 86400000); }

export function slugify(s: string): string {
  return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/&/g, 'and').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
}
export function stripAccents(s: string): string { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }

const STOP = new Set(['fc', 'afc', 'cf', 'sc', 'ssc', 'ac', 'as', 'ss', 'sv', 'osc', 'club', 'de', 'do', 'e', 'da', 'del', '&', 'and', 'sporting', 'clube', 'sad', 'futebol', 'fútbol', 'fussballball', 'fußball', 'balompie', 'balompié', 'rotterdam', 'sports', 'sport', 'lissabon', 'lisboa', 'clube', 'sports', 'the', 'fc.', 'ev', '1.', 'fsv', 'tsg', 'vfl', 'vfb', '1.', 'bayer', 'vier']);
const SPECIAL: Record<string, string> = {
  'paris saint-germain': 'PSG', 'psg': 'PSG', 'bayern munchen': 'FCB', 'fc bayern munchen': 'FCB', 'bayern': 'FCB',
  'borussia dortmund': 'BVB', 'dortmund': 'BVB', 'borussia mönchengladbach': 'BMG', 'manchester united': 'MU', 'manchester city': 'MC',
  'nottingham forest': 'NFO', 'queens park rangers': 'QPR', 'brighton & hove albion': 'BHA', 'wolverhampton wanderers': 'WOL',
  'west ham united': 'WHU', 'atletico madrid': 'ATM', 'club atletico de madrid': 'ATM', 'real madrid': 'RM', 'real betis': 'BET',
  'real sociedad': 'RSO', 'real valladolid': 'VLL', 'real oviedo': 'OVI', 'celta vigo': 'CEL', 'athletic club': 'ATH', 'athletic bilbao': 'ATH',
  'inter milan': 'INT', 'internazionale': 'INT', 'fc internazionale milano': 'INT', 'ac milan': 'MIL', 'milan': 'MIL',
  'juventus': 'JUV', 'napoli': 'NAP', 'ssc napoli': 'NAP', 'roma': 'ROM', 'as roma': 'ROM', 'lazio': 'LAZ', 'ss lazio': 'LAZ',
  'feyenoord': 'FEY', 'feyenoord rotterdam': 'FEY', 'psv': 'PSV', 'psv eindhoven': 'PSV', 'az': 'AZ', 'az alkmaar': 'AZ',
  'ajax': 'AJX', 'afc ajax': 'AJX', 'benfica': 'BEN', 'sport lisboa e benfica': 'BEN', 'porto': 'POR', 'fc porto': 'POR',
  'sporting': 'SPO', 'sporting clube de portugal': 'SPO', 'sporting cp': 'SPO', 'tottenham hotspur': 'TOT', 'tottenham': 'TOT',
  'leicester city': 'LEI', 'leeds united': 'LEE', 'newcastle united': 'NEW', 'sheffield united': 'SHU', 'sheffield wednesday': 'SHW',
  'stade de reims': 'REI', 'stade rennais': 'REN', 'stade brestois': 'BRE', 'saint-etienne': 'ASSE', 'as monaco': 'ASM', 'monaco': 'MON',
  'olympique lyonnais': 'OL', 'olympique marseille': 'OM', 'lille': 'LIL', 'lille osc': 'LIL', 'rc lens': 'RCL', 'lens': 'RCL',
  'eintracht frankfurt': 'SGE', 'rb leipzig': 'RBL', 'bayer leverkusen': 'B04', 'bayer 04 leverkusen': 'B04', 'werder bremen': 'SVW',
  'union berlin': 'FCU', 'mainz 05': 'M05', '1. fc koln': 'KOE', '1. fc köln': 'KOE', 'hamburger sv': 'HSV', 'st pauli': 'STP',
  'west bromwich albion': 'WBA', 'norwich city': 'NOR', 'hull city': 'HUL', 'coventry city': 'COV', 'ipswich town': 'IPS',
  'boavista': 'BOA', 'guimaraes': 'VSC', 'vitoria guimaraes': 'VSC', 'vitoria de guimaraes': 'VSC', 'braga': 'SCB', 'sc braga': 'SCB',
  'bayern munich': 'FCB', 'borussia dortmund': 'BVB', 'stuttgart': 'VFB', 'vfb stuttgart': 'VFB', 'freiburg': 'SCF', 'sc freiburg': 'SCF',
  'hoffenheim': 'TSG', '1899 hoffenheim': 'TSG', 'tsg hoffenheim': 'TSG', 'augsburg': 'FCA', 'fc augsburg': 'FCA',
  'wolfsburg': 'WOB', 'vfl wolfsburg': 'WOB', 'darmstadt': 'SVD', 'heidenheim': 'HDH', '1. fc heidenheim': 'HDH', 'holstein kiel': 'KSV',
  'girona': 'GIR', 'getafe': 'GET', 'valencia': 'VAL', 'sevilla': 'SEV', 'espanyol': 'ESP', 'rayo vallecano': 'RAY', 'osasuna': 'OSA',
  'mallorca': 'MLL', 'alaves': 'ALA', 'deportivo alaves': 'ALA', 'las palmas': 'LPA', 'elche': 'ELC', 'levante': 'LEV',
  'le havre': 'HAC', 'toulouse': 'TFC', 'nice': 'OGC', 'ogc nice': 'OGC', 'strasbourg': 'RCSA', 'rc strasbourg alsace': 'RCSA',
  'montpellier': 'MHSC', 'angers': 'SCO', 'angers sco': 'SCO', 'nantes': 'FCN', 'fc nantes': 'FCN', 'reims': 'REI',
  'atalanta': 'ATA', 'fiorentina': 'FIO', 'bologna': 'BOL', 'torino': 'TOR', 'udinese': 'UDI', 'genoa': 'GEN', 'como': 'COM',
  'parma': 'PAR', 'lecce': 'LEC', 'cagliari': 'CAG', 'verona': 'VER', 'hellas verona': 'VER', 'empoli': 'EMP', 'sassuolo': 'SAS',
  'venezia': 'VEN', 'monza': 'MONZ', 'pisa': 'PIS', 'cremonese': 'CRE', 'sampdoria': 'SAM', 'lecce': 'LEC',
  'sparta rotterdam': 'SPA', 'twente': 'TWE', 'fc twente': 'TWE', 'utrecht': 'UTR', 'fc utrecht': 'UTR', 'heerenveen': 'HEE',
  'sc heerenveen': 'HEE', 'go ahead eagles': 'GAE', 'nec nijmegen': 'NEC', 'nec': 'NEC', 'fortuna sittard': 'FOR', 'pec zwolle': 'PEC',
  'nac breda': 'NAC', 'heracles': 'HER', 'groningen': 'GRO', 'fc groningen': 'GRO', 'excelsior': 'EXC', 'telstar': 'TEL',
  'casa pia': 'CAS', 'estoril': 'EST', 'famalicao': 'FAM', 'gil vicente': 'GIL', 'moreirense': 'MOR', 'arouca': 'ARO',
  'rio ave': 'RIO', 'santa clara': 'SAN', 'nacional': 'NAC', 'estoril praia': 'EST', 'avs': 'AVS', 'tondela': 'TON', 'jagiellonia': 'JAG',
};
export function normTeam(s: string): string { return stripAccents(s).replace(/[.]/g, '').replace(/\s+/g, ' ').trim(); }
export function monogram(team: string): string {
  const n = normTeam(team);
  if (SPECIAL[n]) return SPECIAL[n];
  const bare = n.replace(/\b(fc|afc|cf|sc|ssc|ac|as|ss|sv|osc|club|clube|sporting|sad|cp)\b/g, ' ').replace(/\s+/g, ' ').trim();
  const words = (bare || n).split(/[\s-]+/).filter((w) => w && !STOP.has(w));
  if (words.length === 0) return n.slice(0, 2).toUpperCase();
  if (words.length === 1) return words[0].slice(0, 3).toUpperCase();
  return words.slice(0, 3).map((w) => w[0]).join('').toUpperCase();
}
export function teamColor(team: string): string {
  let h = 0; const s = normTeam(team);
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0;
  const hue = h % 360;
  return `hsl(${hue} 42% 34%)`;
}

const clubIndex: Record<string, any> = {};
for (const c of clubs as any[]) {
  clubIndex[normTeam(c.name)] = c;
  for (const a of c.aliases || []) clubIndex[normTeam(a)] = c;
}
export function clubForTeam(team: string): any | null {
  return clubIndex[normTeam(team)] || null;
}
export function clubByName(name: string): any { return clubIndex[normTeam(name)] || null; }

export function factOfDay(iso: string) {
  const n = Math.floor(new Date(iso + 'T00:00:00Z').getTime() / 86400000);
  return (facts as any[])[n % facts.length];
}
export function factsFor(iso: string) { return onThisDayEntries(iso); }
export function onThisDayEntries(iso: string) {
  const d = new Date(iso + 'T12:00:00Z');
  const m = d.getUTCMonth() + 1, day = d.getUTCDate();
  return (onThisDay as any[]).filter((e) => e.month === m && e.day === day);
}
export function h2h(t1: string, t2: string, limit = 8) {
  const res = historyMatches.filter((m) => (m.t1 === t1 && m.t2 === t2) || (m.t1 === t2 && m.t2 === t1)).sort((a, b) => (a.d < b.d ? 1 : -1));
  const wins = { [t1]: 0, [t2]: 0, d: 0 };
  for (const m of res) { if (m.ft[0] === m.ft[1]) wins.d++; else { const w = m.ft[0] > m.ft[1] ? m.t1 : m.t2; wins[w] = (wins[w] || 0) + 1; } }
  return { matches: res.length, wins, recent: res.slice(0, limit) };
}
export function positionInTable(team: string, leagueId: string) {
  const l = leagueById[leagueId]; if (!l) return null;
  const i = l.table.findIndex((r: any) => r.team === team);
  return i >= 0 ? i + 1 : null;
}
export function teamFixtures(team: string, limit = 6) {
  return allMatches.filter((m) => (m.team1 === team || m.team2 === team) && m.date >= addDays(todayISO(), -30)).sort((a, b) => (a.date + (a.time || '')).localeCompare(b.date + (b.time || ''))).slice(0, limit);
}

export function searchItems() {
  const items: any[] = [];
  const add = (t: string, k: string, h: string, s = '') => items.push({ t, k, h, s: stripAccents(t + ' ' + s) });
  for (const p of players as any[]) add(p.name, 'Player', `/players/${p.slug}`, `${p.country} ${p.position}`);
  for (const c of clubs as any[]) add(c.name, 'Club', `/clubs/${c.slug}`, `${c.city} ${c.country}`);
  for (const l of leagues) add(`${l.name} ${season}`, 'League', `/competitions/${l.id}`, `${l.country} table fixtures results`);
  for (const e of tournaments.world_cup.editions as any[]) add(`${e.year} FIFA World Cup`, 'World Cup', `/world-cup/${e.year}`, `${e.host} ${e.champion} ${e.runner_up}`);
  for (const e of tournaments.women_world_cup.editions as any[]) add(`${e.year} Women’s World Cup`, 'World Cup', `/world-cup/women/${e.year}`, `${e.host} ${e.champion}`);
  add('FIFA World Cup history', 'Hub', '/world-cup'); add('World Cup champions', 'Records', '/world-cup/champions'); add('World Cup records', 'Records', '/world-cup/records');
  add('International football', 'Hub', '/international'); add('UEFA European Championship', 'Tournament', '/international/euro'); add('Copa América', 'Tournament', '/international/copa-america');
  add('Africa Cup of Nations', 'Tournament', '/international/afcon'); add('AFC Asian Cup', 'Tournament', '/international/asian-cup'); add('CONCACAF Gold Cup', 'Tournament', '/international/gold-cup');
  add('UEFA Champions League', 'Competition', '/competitions/champions-league'); add('AFC Champions League', 'Competition', '/competitions/afc-champions-league'); add('Leagues around the world', 'Hub', '/competitions/world-leagues');
  for (const a of articles as any[]) add(a.title, 'Article', `/history/articles/${a.slug}`, a.dek);
  for (const q of quizzes as any[]) add(q.title, 'Quiz', `/quiz/${q.slug}`, q.dek);
  add('On this day in football', 'History', '/history/on-this-day'); add('Football timeline', 'History', '/history/timeline'); add('Football facts', 'Facts', '/facts');
  add('Muhammad Nouman', 'About', '/about', 'founder');
  return items;
}
