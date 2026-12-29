#!/usr/bin/env python3
"""Curated, source-noted tournament history for GoalMetrics (original editorial data).
Sources: FIFA, UEFA, CONMEBOL, CAF, AFC, CONCACAF official archives and Wikipedia edition lists."""
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'curated'
OUT.mkdir(parents=True, exist_ok=True)

WC = [
 dict(year=1930, host='Uruguay', champion='Uruguay', runner_up='Argentina', third='United States', fourth='Yugoslavia', final_score='4-2', final_venue='Estadio Centenario, Montevideo', top_scorer='Guillermo Stábile', top_scorer_team='Argentina', top_scorer_goals=8, golden_ball=None, note='The first World Cup: 13 teams, one group in Montevideo after a transatlantic voyage.'),
 dict(year=1934, host='Italy', champion='Italy', runner_up='Czechoslovakia', third='Germany', fourth='Austria', final_score='2-1 (a.e.t.)', final_venue='Stadio Nazionale, Rome', top_scorer='Oldřich Nejedlý', top_scorer_team='Czechoslovakia', top_scorer_goals=5, golden_ball=None, note='The first tournament with a straight knockout format; hosts Italy won on home soil.'),
 dict(year=1938, host='France', champion='Italy', runner_up='Hungary', third='Brazil', fourth='Sweden', final_score='4-2', final_venue='Stade Olympique de Colombes, Paris', top_scorer='Leônidas', top_scorer_team='Brazil', top_scorer_goals=7, golden_ball=None, note='Italy became the first back-to-back champions; the last World Cup before a 12-year break.'),
 dict(year=1950, host='Brazil', champion='Uruguay', runner_up='Brazil', third='Sweden', fourth='Spain', final_score='2-1', final_venue='Estádio do Maracanã, Rio de Janeiro', top_scorer='Ademir', top_scorer_team='Brazil', top_scorer_goals=8, golden_ball=None, note='Decided by a final-round group match. Uruguay’s win over Brazil is remembered as the Maracanazo.'),
 dict(year=1954, host='Switzerland', champion='West Germany', runner_up='Hungary', third='Austria', fourth='Uruguay', final_score='3-2', final_venue='Wankdorf Stadium, Bern', top_scorer='Sándor Kocsis', top_scorer_team='Hungary', top_scorer_goals=11, golden_ball=None, note='The Miracle of Bern: underdogs West Germany overturned the Mighty Magyars from 2-0 down.'),
 dict(year=1958, host='Sweden', champion='Brazil', runner_up='Sweden', third='France', fourth='West Germany', final_score='5-2', final_venue='Råsundastadion, Stockholm', top_scorer='Just Fontaine', top_scorer_team='France', top_scorer_goals=13, golden_ball=None, note='A 17-year-old Pelé announced himself; Fontaine’s 13 goals remain a single-tournament record.'),
 dict(year=1962, host='Chile', champion='Brazil', runner_up='Czechoslovakia', third='Chile', fourth='Yugoslavia', final_score='3-1', final_venue='Estadio Nacional, Santiago', top_scorer='Six players (4 goals each)', top_scorer_team='Various', top_scorer_goals=4, golden_ball=None, note='Brazil defended the title with Garrincha starring; the top-scorer crown was shared by six players.'),
 dict(year=1966, host='England', champion='England', runner_up='West Germany', third='Portugal', fourth='Soviet Union', final_score='4-2 (a.e.t.)', final_venue='Wembley Stadium, London', top_scorer='Eusébio', top_scorer_team='Portugal', top_scorer_goals=9, golden_ball=None, note='England’s only World Cup, with Geoff Hurst’s hat-trick in the final.'),
 dict(year=1970, host='Mexico', champion='Brazil', runner_up='Italy', third='West Germany', fourth='Uruguay', final_score='4-1', final_venue='Estadio Azteca, Mexico City', top_scorer='Gerd Müller', top_scorer_team='West Germany', top_scorer_goals=10, golden_ball=None, note='The first World Cup broadcast in colour; Brazil’s third title brought the Jules Rimet trophy permanently.'),
 dict(year=1974, host='West Germany', champion='West Germany', runner_up='Netherlands', third='Poland', fourth='Brazil', final_score='2-1', final_venue='Olympiastadion, Munich', top_scorer='Grzegorz Lato', top_scorer_team='Poland', top_scorer_goals=7, golden_ball=None, note='The first tournament to use the new FIFA World Cup trophy. Total Football’s Netherlands lost the final.'),
 dict(year=1978, host='Argentina', champion='Argentina', runner_up='Netherlands', third='Brazil', fourth='Italy', final_score='3-1 (a.e.t.)', final_venue='Estadio Monumental, Buenos Aires', top_scorer='Mario Kempes', top_scorer_team='Argentina', top_scorer_goals=6, golden_ball=None, note='Argentina won their first title at home; Kempes scored twice in the final.'),
 dict(year=1982, host='Spain', champion='Italy', runner_up='West Germany', third='Poland', fourth='France', final_score='3-1', final_venue='Estadio Santiago Bernabéu, Madrid', top_scorer='Paolo Rossi', top_scorer_team='Italy', top_scorer_goals=6, golden_ball='Paolo Rossi', note='The first 24-team World Cup. Rossi’s six goals and Italy’s 3-2 win over Brazil are legend.'),
 dict(year=1986, host='Mexico', champion='Argentina', runner_up='West Germany', third='France', fourth='Belgium', final_score='3-2', final_venue='Estadio Azteca, Mexico City', top_scorer='Gary Lineker', top_scorer_team='England', top_scorer_goals=6, golden_ball='Diego Maradona', note='Maradona’s tournament: the Hand of God and the Goal of the Century against England.'),
 dict(year=1990, host='Italy', champion='West Germany', runner_up='Argentina', third='Italy', fourth='England', final_score='1-0', final_venue='Stadio Olimpico, Rome', top_scorer='Salvatore Schillaci', top_scorer_team='Italy', top_scorer_goals=6, golden_ball='Salvatore Schillaci', note='A tight, defensive tournament settled by Andreas Brehme’s penalty.'),
 dict(year=1994, host='United States', champion='Brazil', runner_up='Italy', third='Sweden', fourth='Bulgaria', final_score='0-0 (Brazil won 3-2 on penalties)', final_venue='Rose Bowl, Pasadena', top_scorer='Hristo Stoichkov & Oleg Salenko', top_scorer_team='Bulgaria & Russia', top_scorer_goals=6, golden_ball='Romário', note='The first final decided on penalties; Brazil’s fourth title, their first in 24 years.'),
 dict(year=1998, host='France', champion='France', runner_up='Brazil', third='Croatia', fourth='Netherlands', final_score='3-0', final_venue='Stade de France, Saint-Denis', top_scorer='Davor Šuker', top_scorer_team='Croatia', top_scorer_goals=6, golden_ball='Ronaldo', note='The first 32-team World Cup. Zidane scored twice in the final for France.'),
 dict(year=2002, host='South Korea & Japan', champion='Brazil', runner_up='Germany', third='Turkey', fourth='South Korea', final_score='2-0', final_venue='International Stadium, Yokohama', top_scorer='Ronaldo', top_scorer_team='Brazil', top_scorer_goals=8, golden_ball='Oliver Kahn', note='The first World Cup in Asia. Ronaldo scored both goals in the final to reach a record 15 career World Cup goals at the time.'),
 dict(year=2006, host='Germany', champion='Italy', runner_up='France', third='Germany', fourth='Portugal', final_score='1-1 (Italy won 5-3 on penalties)', final_venue='Olympiastadion, Berlin', top_scorer='Miroslav Klose', top_scorer_team='Germany', top_scorer_goals=5, golden_ball='Fabio Cannavaro', note='Zidane’s headbutt and Italy’s fourth title.'),
 dict(year=2010, host='South Africa', champion='Spain', runner_up='Netherlands', third='Germany', fourth='Uruguay', final_score='1-0 (a.e.t.)', final_venue='Soccer City, Johannesburg', top_scorer='Thomas Müller', top_scorer_team='Germany', top_scorer_goals=5, golden_ball='Diego Forlán', note='The first World Cup in Africa. Andrés Iniesta’s 116th-minute goal gave Spain their first title.'),
 dict(year=2014, host='Brazil', champion='Germany', runner_up='Argentina', third='Netherlands', fourth='Brazil', final_score='1-0 (a.e.t.)', final_venue='Estádio do Maracanã, Rio de Janeiro', top_scorer='James Rodríguez', top_scorer_team='Colombia', top_scorer_goals=6, golden_ball='Lionel Messi', note='Germany’s 7-1 semi-final win over Brazil, then Mario Götze’s winner in the final.'),
 dict(year=2018, host='Russia', champion='France', runner_up='Croatia', third='Belgium', fourth='England', final_score='4-2', final_venue='Luzhniki Stadium, Moscow', top_scorer='Harry Kane', top_scorer_team='England', top_scorer_goals=6, golden_ball='Luka Modrić', note='The first World Cup with VAR. Croatia reached their first final.'),
 dict(year=2022, host='Qatar', champion='Argentina', runner_up='France', third='Croatia', fourth='Morocco', final_score='3-3 (Argentina won 4-2 on penalties)', final_venue='Lusail Stadium, Lusail', top_scorer='Kylian Mbappé', top_scorer_team='France', top_scorer_goals=8, golden_ball='Lionel Messi', note='The first World Cup in the Middle East and the last 32-team edition. Mbappé’s hat-trick could not stop Argentina; Messi completed his career with the trophy.'),
 dict(year=2026, host='Canada, Mexico & United States', champion='Spain', runner_up='Argentina', third='England', fourth='France', final_score='1-0 (a.e.t.)', final_venue='New York New Jersey Stadium, New Jersey', top_scorer='Kylian Mbappé', top_scorer_team='France', top_scorer_goals=10, golden_ball=None, note='The first 48-team World Cup. Ferran Torres scored the only goal as Spain won their second title. England beat France 6-4 for third place; Mbappé’s 10 goals were the most in one edition since Gerd Müller in 1970.'),
]

WC_WOMEN = [
 dict(year=1991, host='China', champion='United States', runner_up='Norway', final_score='2-1 (a.e.t.)', final_venue='Tianhe Stadium, Guangzhou', top_scorer='Michelle Akers', top_scorer_team='United States', top_scorer_goals=10, note='The first official FIFA Women’s World Cup, with 12 teams.'),
 dict(year=1995, host='Sweden', champion='Norway', runner_up='Germany', final_score='2-0', final_venue='Råsundastadion, Stockholm', top_scorer='Ann-Kristin Aarønes', top_scorer_team='Norway', top_scorer_goals=6, note='Norway, unbeaten throughout, won their first title.'),
 dict(year=1999, host='United States', champion='United States', runner_up='China', final_score='0-0 (USA won 5-4 on penalties)', final_venue='Rose Bowl, Pasadena', top_scorer='Sissi & Sun Wen', top_scorer_team='Brazil & China', top_scorer_goals=7, note='Brandi Chastain’s winning penalty at the Rose Bowl in front of more than 90,000 fans.'),
 dict(year=2003, host='United States', champion='Germany', runner_up='Sweden', final_score='2-1 (a.e.t.)', final_venue='Home Depot Center, Carson', top_scorer='Birgit Prinz', top_scorer_team='Germany', top_scorer_goals=7, note='Nia Künzer’s golden goal won Germany their first title.'),
 dict(year=2007, host='China', champion='Germany', runner_up='Brazil', final_score='2-0', final_venue='Hongkou Stadium, Shanghai', top_scorer='Marta', top_scorer_team='Brazil', top_scorer_goals=7, note='Germany did not concede a goal all tournament and became the first repeat champions.'),
 dict(year=2011, host='Germany', champion='Japan', runner_up='United States', final_score='2-2 (Japan won 3-1 on penalties)', final_venue='Waldstadion, Frankfurt', top_scorer='Homare Sawa', top_scorer_team='Japan', top_scorer_goals=5, note='Japan came back twice and won on penalties, months after the 2011 earthquake and tsunami.'),
 dict(year=2015, host='Canada', champion='United States', runner_up='Japan', final_score='5-2', final_venue='BC Place, Vancouver', top_scorer='Carli Lloyd', top_scorer_team='United States', top_scorer_goals=6, note='Carli Lloyd scored a hat-trick inside the first 16 minutes of the final.'),
 dict(year=2019, host='France', champion='United States', runner_up='Netherlands', final_score='2-0', final_venue='Parc Olympique Lyonnais, Décines', top_scorer='Ellen White, Alex Morgan & Megan Rapinoe', top_scorer_team='England & United States', top_scorer_goals=6, note='The USA defended their title and won a fourth World Cup.'),
 dict(year=2023, host='Australia & New Zealand', champion='Spain', runner_up='England', final_score='1-0', final_venue='Stadium Australia, Sydney', top_scorer='Hinata Miyazawa', top_scorer_team='Japan', top_scorer_goals=5, note='The first 32-team Women’s World Cup. Olga Carmona’s goal won Spain their first title.'),
]
WC_WOMEN_NEXT = dict(year=2027, host='Brazil', dates='24 June – 25 July 2027', teams=32, status='Scheduled')

EURO = [
 dict(year=1960, host='France', winner='Soviet Union', runner_up='Yugoslavia', score='2-1 (a.e.t.)'),
 dict(year=1964, host='Spain', winner='Spain', runner_up='Soviet Union', score='2-1'),
 dict(year=1968, host='Italy', winner='Italy', runner_up='Yugoslavia', score='1-1, replay 2-0'),
 dict(year=1972, host='Belgium', winner='West Germany', runner_up='Soviet Union', score='3-0'),
 dict(year=1976, host='Yugoslavia', winner='Czechoslovakia', runner_up='West Germany', score='2-2 (Czechoslovakia won 5-3 on penalties)'),
 dict(year=1980, host='Italy', winner='West Germany', runner_up='Belgium', score='2-1'),
 dict(year=1984, host='France', winner='France', runner_up='Spain', score='2-0'),
 dict(year=1988, host='West Germany', winner='Netherlands', runner_up='Soviet Union', score='2-0'),
 dict(year=1992, host='Sweden', winner='Denmark', runner_up='Germany', score='2-0'),
 dict(year=1996, host='England', winner='Germany', runner_up='Czech Republic', score='2-1 (a.e.t., golden goal)'),
 dict(year=2000, host='Belgium & Netherlands', winner='France', runner_up='Italy', score='2-1 (a.e.t., golden goal)'),
 dict(year=2004, host='Portugal', winner='Portugal', runner_up='Greece', score='1-0'),
 dict(year=2008, host='Austria & Switzerland', winner='Spain', runner_up='Germany', score='1-0'),
 dict(year=2012, host='Poland & Ukraine', winner='Spain', runner_up='Italy', score='4-0'),
 dict(year=2016, host='France', winner='Portugal', runner_up='France', score='1-0 (a.e.t.)'),
 dict(year=2020, host='Pan-European (played 2021)', winner='Italy', runner_up='England', score='1-1 (Italy won 3-2 on penalties)'),
 dict(year=2024, host='Germany', winner='Spain', runner_up='England', score='2-1'),
]

COPA = [
 (1916,'Uruguay','Argentina'),(1917,'Uruguay','Brazil'),(1919,'Brazil','Uruguay'),(1920,'Uruguay','Argentina'),
 (1921,'Argentina','Brazil'),(1922,'Brazil','Paraguay'),(1923,'Uruguay','Argentina'),(1924,'Uruguay','Argentina'),
 (1925,'Argentina','Brazil'),(1926,'Uruguay','Argentina'),(1927,'Argentina','Uruguay'),(1929,'Argentina','Paraguay'),
 (1935,'Uruguay','Argentina'),(1937,'Argentina','Brazil'),(1939,'Peru','Uruguay'),(1941,'Argentina','Uruguay'),
 (1942,'Uruguay','Argentina'),(1945,'Argentina','Brazil'),(1946,'Argentina','Brazil'),(1947,'Argentina','Paraguay'),
 (1949,'Brazil','Paraguay'),(1953,'Paraguay','Brazil'),(1955,'Argentina','Chile'),(1956,'Uruguay','Chile'),
 (1957,'Argentina','Brazil'),(1959,'Argentina','Brazil'),(1959,'Uruguay','Argentina'),(1963,'Bolivia','Paraguay'),
 (1967,'Uruguay','Argentina'),(1975,'Peru','Colombia'),(1979,'Paraguay','Chile'),(1983,'Uruguay','Brazil'),
 (1987,'Uruguay','Chile'),(1989,'Brazil','Uruguay'),(1991,'Argentina','Brazil'),(1993,'Argentina','Mexico'),
 (1995,'Uruguay','Brazil'),(1997,'Brazil','Bolivia'),(1999,'Brazil','Uruguay'),(2001,'Colombia','Mexico'),
 (2004,'Brazil','Argentina'),(2007,'Brazil','Argentina'),(2011,'Uruguay','Paraguay'),(2015,'Chile','Argentina'),
 (2016,'Chile','Argentina'),(2019,'Brazil','Peru'),(2021,'Argentina','Brazil'),(2024,'Argentina','Colombia'),
]
COPA_LABEL = {(1959,0):'1959 (Argentina)', (1959,1):'1959 (Ecuador)', (2016,0):'2016 Copa América Centenario'}
copa, ycount = [], {}
for y, w, r in COPA:
    n = ycount.get(y, 0); ycount[y] = n + 1
    copa.append(dict(year=y, label=COPA_LABEL.get((y, n), str(y)), winner=w, runner_up=r))
FINAL_SCORES_COPA = {1993:'2-1',1995:'1-1 (Uruguay 5-3 pens)',1997:'3-1',1999:'3-0',2001:'1-0',2004:'2-2 (Brazil 4-2 pens)',2007:'3-0',2011:'3-0',2015:'0-0 (Chile 4-1 pens)',2016:'0-0 (Chile 4-2 pens)',2019:'3-1',2021:'1-0',2024:'1-0 (a.e.t.)'}
for e in copa:
    if e['year'] in FINAL_SCORES_COPA: e['score'] = FINAL_SCORES_COPA[e['year']]

AFCON = [
 (1957,'Egypt','Ethiopia','4-0'),(1959,'Egypt','Sudan','2-1'),(1962,'Ethiopia','Egypt','4-2 (a.e.t.)'),(1963,'Ghana','Sudan','3-0'),
 (1965,'Ghana','Tunisia','3-2 (a.e.t.)'),(1968,'DR Congo','Ghana','1-0'),(1970,'Sudan','Ghana','1-0'),(1972,'Congo','Mali','3-2'),
 (1974,'DR Congo (as Zaire)','Zambia','2-0, replay 2-0'),(1976,'Morocco','Guinea','Final group'),(1978,'Ghana','Uganda','2-0'),(1980,'Nigeria','Algeria','3-0'),
 (1982,'Ghana','Libya','1-1 (Ghana 7-6 pens)'),(1984,'Cameroon','Nigeria','3-1'),(1986,'Egypt','Cameroon','0-0 (Egypt 5-4 pens)'),(1988,'Cameroon','Nigeria','1-0'),
 (1990,'Algeria','Nigeria','1-0'),(1992,'Ivory Coast','Ghana','0-0 (Ivory Coast 11-10 pens)'),(1994,'Nigeria','Zambia','2-1'),(1996,'South Africa','Tunisia','2-0'),
 (1998,'Egypt','South Africa','2-0'),(2000,'Cameroon','Nigeria','2-2 (Cameroon 4-3 pens)'),(2002,'Cameroon','Senegal','0-0 (Cameroon 4-3 pens)'),(2004,'Tunisia','Morocco','2-1'),
 (2006,'Egypt','Ivory Coast','0-0 (Egypt 4-2 pens)'),(2008,'Egypt','Cameroon','1-0'),(2010,'Egypt','Ghana','1-0'),(2012,'Zambia','Ivory Coast','0-0 (Zambia 8-7 pens)'),
 (2013,'Nigeria','Burkina Faso','1-0'),(2015,'Ivory Coast','Ghana','0-0 (Ivory Coast 9-8 pens)'),(2017,'Cameroon','Egypt','2-1'),(2019,'Algeria','Senegal','1-0'),
 (2021,'Senegal','Egypt','0-0 (Senegal 4-2 pens)'),(2023,'Ivory Coast','Nigeria','2-1 (a.e.t.)'),(2025,'Senegal','Morocco','1-0 (a.e.t.)'),
]
afcon = [dict(year=y, winner=w, runner_up=r, score=s) for y, w, r, s in AFCON]

ASIAN = [
 (1956,'South Korea','Israel',None),(1960,'South Korea','Israel',None),(1964,'Israel','India',None),(1968,'Iran','Burma',None),
 (1972,'Iran','South Korea',None),(1976,'Iran','Kuwait',None),(1980,'Kuwait','South Korea',None),(1984,'Saudi Arabia','China',None),
 (1988,'Saudi Arabia','South Korea',None),(1992,'Japan','Saudi Arabia','1-0'),(1996,'Saudi Arabia','United Arab Emirates','0-0 (Saudi Arabia 4-2 pens)'),
 (2000,'Japan','Saudi Arabia','1-0'),(2004,'Japan','China','3-1'),(2007,'Iraq','Saudi Arabia','1-0'),(2011,'Japan','Australia','1-0 (a.e.t.)'),
 (2015,'Australia','South Korea','2-1 (a.e.t.)'),(2019,'Qatar','Japan','3-1'),(2023,'Qatar','Jordan','3-1'),
]
asian = [dict(year=y, winner=w, runner_up=r, score=s) for y, w, r, s in ASIAN]

GOLD = [
 (1991,'United States','Honduras','2-1 (pens)'),(1993,'Mexico','United States','4-0'),(1996,'Mexico','Brazil','2-0'),(1998,'Mexico','United States','1-0'),
 (2000,'Canada','Colombia','2-0'),(2002,'United States','Costa Rica','2-0'),(2005,'United States','Panama','0-0 (USA 3-1 pens)'),(2007,'United States','Mexico','2-1'),
 (2009,'Mexico','United States','5-0'),(2011,'Mexico','United States','4-2'),(2013,'United States','Panama','1-0'),(2015,'Mexico','Jamaica','3-1'),
 (2017,'United States','Jamaica','2-1'),(2019,'Mexico','United States','1-0'),(2021,'United States','Mexico','1-0 (a.e.t.)'),(2023,'Mexico','Panama','1-0'),
]
gold = [dict(year=y, winner=w, runner_up=r, score=s) for y, w, r, s in GOLD]

CONFED = [
 dict(year=1997, winner='Brazil', runner_up='Australia', score='6-0'), dict(year=1999, winner='Mexico', runner_up='Brazil', score='4-3'),
 dict(year=2001, winner='France', runner_up='Japan', score='1-0'), dict(year=2003, winner='France', runner_up='Cameroon', score='1-0 (a.e.t., golden goal)'),
 dict(year=2005, winner='Brazil', runner_up='Argentina', score='4-1'), dict(year=2009, winner='Brazil', runner_up='United States', score='3-2'),
 dict(year=2013, winner='Brazil', runner_up='Spain', score='3-0'), dict(year=2017, winner='Germany', runner_up='Chile', score='1-0'),
]

def tally(rows, key='winner'):
    t = {}
    for r in rows:
        t[r[key]] = t.get(r[key], 0) + 1
    return sorted(t.items(), key=lambda x: (-x[1], x[0]))

UCL = [(1956,'Real Madrid','Stade de Reims'),(1957,'Real Madrid','Fiorentina'),(1958,'Real Madrid','AC Milan'),(1959,'Real Madrid','Stade de Reims'),(1960,'Real Madrid','Eintracht Frankfurt'),
(1961,'Benfica','Barcelona'),(1962,'Benfica','Real Madrid'),(1963,'AC Milan','Benfica'),(1964,'Inter Milan','Real Madrid'),(1965,'Inter Milan','Benfica'),
(1966,'Real Madrid','Partizan'),(1967,'Celtic','Inter Milan'),(1968,'Manchester United','Benfica'),(1969,'AC Milan','Ajax'),(1970,'Feyenoord','Celtic'),
(1971,'Ajax','Panathinaikos'),(1972,'Ajax','Inter Milan'),(1973,'Ajax','Juventus'),(1974,'Bayern Munich','Atlético Madrid'),(1975,'Bayern Munich','Leeds United'),
(1976,'Bayern Munich','Saint-Étienne'),(1977,'Liverpool','Borussia Mönchengladbach'),(1978,'Liverpool','Club Brugge'),(1979,'Nottingham Forest','Malmö FF'),(1980,'Nottingham Forest','Hamburger SV'),
(1981,'Liverpool','Real Madrid'),(1982,'Aston Villa','Bayern Munich'),(1983,'Hamburger SV','Juventus'),(1984,'Liverpool','Roma'),(1985,'Juventus','Liverpool'),
(1986,'Steaua București','Barcelona'),(1987,'Porto','Bayern Munich'),(1988,'PSV Eindhoven','Benfica'),(1989,'AC Milan','Steaua București'),(1990,'AC Milan','Benfica'),
(1991,'Red Star Belgrade','Marseille'),(1992,'Barcelona','Sampdoria'),(1993,'Marseille','AC Milan'),(1994,'AC Milan','Barcelona'),(1995,'Ajax','AC Milan'),
(1996,'Juventus','Ajax'),(1997,'Borussia Dortmund','Juventus'),(1998,'Real Madrid','Juventus'),(1999,'Manchester United','Bayern Munich'),(2000,'Real Madrid','Valencia'),
(2001,'Bayern Munich','Valencia'),(2002,'Real Madrid','Bayer Leverkusen'),(2003,'AC Milan','Juventus'),(2004,'Porto','Monaco'),(2005,'Liverpool','AC Milan'),
(2006,'Barcelona','Arsenal'),(2007,'AC Milan','Liverpool'),(2008,'Manchester United','Chelsea'),(2009,'Barcelona','Manchester United'),(2010,'Inter Milan','Bayern Munich'),
(2011,'Barcelona','Manchester United'),(2012,'Chelsea','Bayern Munich'),(2013,'Bayern Munich','Borussia Dortmund'),(2014,'Real Madrid','Atlético Madrid'),(2015,'Barcelona','Juventus'),
(2016,'Real Madrid','Atlético Madrid'),(2017,'Real Madrid','Juventus'),(2018,'Real Madrid','Liverpool'),(2019,'Liverpool','Tottenham Hotspur'),(2020,'Bayern Munich','Paris Saint-Germain'),
(2021,'Chelsea','Manchester City'),(2022,'Real Madrid','Liverpool'),(2023,'Manchester City','Inter Milan'),(2024,'Real Madrid','Borussia Dortmund'),(2025,'Paris Saint-Germain','Inter Milan')]
ucl = [dict(year=y, winner=w, runner_up=r) for y, w, r in UCL]

AFC_CL = [(2012,'Ulsan Hyundai','Al-Ahli'),(2013,'Guangzhou Evergrande','FC Seoul'),(2014,'Western Sydney Wanderers','Al-Hilal'),(2015,'Guangzhou Evergrande','Al-Ahli'),
(2016,'Jeonbuk Hyundai Motors','Al-Ain'),(2017,'Urawa Red Diamonds','Al-Hilal'),(2018,'Kashima Antlers','Persepolis'),(2019,'Al-Hilal','Urawa Red Diamonds'),
(2020,'Ulsan Hyundai','Persepolis'),(2021,'Al-Hilal','Pohang Steelers'),(2022,'Urawa Red Diamonds','Al-Hilal'),(2023,'Al-Ain','Yokohama F. Marinos'),
(2024,'Al-Ahli (Saudi Arabia)','Kawasaki Frontale'),(2025,'Al-Ahli (Saudi Arabia)','Repeat champions (AFC Champions League Elite)')]
afc_cl = [dict(year=y, winner=w, runner_up=r, label=f'{y-1}/{y}' if y >= 2024 else str(y)) for y, w, r in AFC_CL]

data = dict(
  world_cup=dict(name='FIFA World Cup', editions=WC, tally=tally(WC,'champion'),
    upcoming=[dict(year=2030, host='Morocco, Portugal & Spain (centenary matches in Argentina, Paraguay & Uruguay)', status='Hosts confirmed'),
              dict(year=2034, host='Saudi Arabia', status='Hosts confirmed')]),
  women_world_cup=dict(name='FIFA Women’s World Cup', editions=WC_WOMEN, next=WC_WOMEN_NEXT, tally=tally(WC_WOMEN,'champion')),
  euro=dict(name='UEFA European Championship', editions=EURO, tally=tally(EURO)),
  copa_america=dict(name='Copa América', editions=copa, tally=tally(copa)),
  afcon=dict(name='Africa Cup of Nations', editions=afcon, tally=tally(afcon), note='The 2025 final was played in January 2026 in Rabat. Senegal beat Morocco 1-0 after extra time; CAF later stripped Senegal of the title, and the Court of Arbitration for Sport reinstated Senegal as champions on 24 November 2026.'),
  asian_cup=dict(name='AFC Asian Cup', editions=asian, tally=tally(asian), next=dict(year=2027, host='Saudi Arabia', status='Scheduled')),
  gold_cup=dict(name='CONCACAF Gold Cup', editions=gold, tally=tally(gold), note='Edition list covers 1991–2023.'),
  confederations=dict(name='FIFA Confederations Cup', editions=CONFED, tally=tally(CONFED), note='Contested 1997–2017, then discontinued.'),
  ucl=dict(name='UEFA Champions League', editions=ucl, tally=tally(ucl), note='European Cup (1956–1992) and UEFA Champions League (1993 onwards). Edition list covers 1956–2025.'),
  afc_cl=dict(name='AFC Champions League', editions=afc_cl, tally=tally(afc_cl), note='From the 2024/25 season the competition is called the AFC Champions League Elite.'),
)
(OUT / 'tournaments.json').write_text(json.dumps(data, ensure_ascii=False, indent=1))
print('tournaments written', {k: len(v.get('editions', [])) for k, v in data.items()})
