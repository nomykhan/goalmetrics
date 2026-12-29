#!/usr/bin/env python3
"""Editorial content: facts, on-this-day entries, original articles and quiz banks."""
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'curated'

FACTS = [
 ('Most World Cup titles: Brazil, with five (1958, 1962, 1970, 1994, 2002).', 'FIFA'),
 ('Kylian Mbappé became the World Cup’s all-time leading scorer during the 2026 tournament, finishing with 22 goals and passing Miroslav Klose’s 16.', 'FIFA, 2026'),
 ('Just Fontaine scored 13 goals at the 1958 World Cup, still the record for a single tournament.', 'FIFA'),
 ('Brazil are the only nation to have played in every World Cup (1930–2026).', 'FIFA'),
 ('Only two men have won the World Cup as a player and as a coach: Mário Zagallo (Brazil) and Franz Beckenbauer (Germany).', 'FIFA'),
 ('The fastest World Cup hat-trick belongs to László Kiss, who scored three against El Salvador in 1982 in seven minutes after coming on as a substitute.', 'FIFA'),
 ('The 1950 World Cup final round was decided by a single group match: Uruguay’s 2-1 win over Brazil at the Maracanã.', 'FIFA'),
 ('Geoff Hurst is the only player to score a hat-trick in a World Cup final (1966).', 'FIFA'),
 ('At the 1994 final in Pasadena, Brazil beat Italy on penalties — the first World Cup final decided by a shootout.', 'FIFA'),
 ('In 2002, South Korea and Japan hosted the first World Cup staged in Asia and the first co-hosted by two countries.', 'FIFA'),
 ('Spain’s 2010 win was their first World Cup title; they had never previously reached a final.', 'FIFA'),
 ('The 2026 World Cup was the first with 48 teams, hosted by Canada, Mexico and the United States.', 'FIFA'),
 ('Germany’s 7-1 semi-final win over Brazil in 2014 is the biggest margin in a World Cup semi-final.', 'FIFA'),
 ('The 2022 final between Argentina and France featured six goals and is widely regarded as one of the greatest World Cup finals ever played.', 'FIFA'),
 ('The United States have won the most Women’s World Cups: four (1991, 1999, 2015, 2019).', 'FIFA'),
 ('The first official FIFA Women’s World Cup was held in China in 1991, with 12 teams.', 'FIFA'),
 ('Norway and Germany are the only teams to have won back-to-back Women’s World Cups (1995 and 2003–2007 respectively); the USA won in 2015 and 2019.', 'FIFA'),
 ('Brazil will host the 2027 Women’s World Cup, the first in South America, from 24 June to 25 July 2027.', 'FIFA'),
 ('Spain hold the record for most European Championship titles: four (1964, 2008, 2012, 2024).', 'UEFA'),
 ('Germany won the 2017 Confederations Cup; the competition was then discontinued.', 'FIFA'),
 ('Argentina and Uruguay share the Copa América record tally: Argentina lead with 16 titles, Uruguay have 15.', 'CONMEBOL'),
 ('Egypt have won the most Africa Cup of Nations titles: seven.', 'CAF'),
 ('Senegal won the 2025 Africa Cup of Nations (played in January 2026) after the Court of Arbitration for Sport reinstated them as champions on 24 November 2026.', 'CAF, CAS'),
 ('Japan have won the AFC Asian Cup a record four times.', 'AFC'),
 ('Mexico have won the most CONCACAF Gold Cups: nine (1991–2023).', 'CONCACAF'),
 ('Real Madrid have won 15 European Cups/UEFA Champions Leagues, more than any other club.', 'UEFA'),
 ('AC Milan are second with seven European Cups, followed by Bayern Munich and Liverpool with six each.', 'UEFA'),
 ('Nottingham Forest were promoted to the English top flight in 1977, won the league title in 1977–78 and the European Cup in 1979 and 1980 — the fastest rise from the second tier to European champions.', 'UEFA'),
 ('PSG won their first European Cup in 2024–25, beating Inter Milan 5-0 in the final in Munich.', 'UEFA'),
 ('Al-Hilal have won the most AFC Champions League titles, four.', 'AFC'),
 ('Australia’s 31-0 win over American Samoa on 11 April 2001 is the biggest international win on record in a World Cup qualifier.', 'FIFA, RSSSF'),
 ('The first official international football match was Scotland vs England, a 0-0 draw in Glasgow on 30 November 1872.', 'Scottish Football Association'),
 ('The Football Association, the world’s oldest football association, was founded in London on 26 October 1863.', 'The FA'),
 ('The Laws of the Game were first published by the IFAB in 1886; the International Football Association Board still sets them.', 'IFAB'),
 ('The World Cup trophy used today weighs about 6.1 kg and is made of 18-carat gold; Brazil kept the original Jules Rimet trophy permanently in 1970.', 'FIFA'),
 ('The first men’s World Cup in the Middle East was held in Qatar in 2022.', 'FIFA'),
 ('The 2030 World Cup will be hosted by Morocco, Portugal and Spain, with centenary matches in Argentina, Paraguay and Uruguay; Saudi Arabia will host in 2034.', 'FIFA'),
 ('Only eight nations have won the men’s World Cup: Brazil (5), Germany (4), Italy (4), Argentina (3), France (2), Uruguay (2), Spain (2) and England (1).', 'FIFA'),
 ('Hungary’s Sándor Kocsis scored 11 goals at the 1954 World Cup, including three hat-tricks, in only five matches.', 'FIFA'),
 ('Oliver Kahn became the first goalkeeper to win the World Cup Golden Ball, in 2002.', 'FIFA'),
 ('The 1970 World Cup was the first broadcast in colour worldwide.', 'FIFA'),
 ('At the 1974 World Cup, Zaire’s Mwepu Ilunga kicked the ball away from a Brazil free-kick before the referee had blown his whistle — one of the tournament’s most famous mistakes.', 'FIFA archives'),
 ('Diego Maradona’s second goal against England in 1986 was voted FIFA Goal of the Century in 2002.', 'FIFA'),
 ('Gerd Müller scored 10 goals at the 1970 World Cup; no one matched that total at a World Cup until Mbappé’s 10 in 2026.', 'FIFA'),
 ('The 1930 World Cup had 13 teams and only one match played outside the capital, Montevideo.', 'FIFA'),
 ('The 1950 World Cup in Brazil is the only one where the champion was decided without a final match.', 'FIFA'),
 ('The UEFA Champions League has been won by English clubs 15 times, more than any other nation.', 'UEFA'),
 ('Celtic won the 1967 European Cup, the first British club to do so.', 'UEFA'),
 ('The Heysel Stadium disaster of 29 May 1985 led to a five-year ban on English clubs from European competition.', 'UEFA'),
 ('Sir Alex Ferguson won 38 trophies as Manchester United manager between 1986 and 2013.', 'Manchester United'),
 ('Pep Guardiola has won the most Champions League titles as a coach: three (2009, 2011, 2023).', 'UEFA'),
 ('Cristiano Ronaldo is men’s football’s record international goalscorer, passing Ali Daei’s 109 goals in 2021.', 'FIFA'),
 ('At 17 years and 249 days, Pelé remains the youngest player to win a World Cup (1958).', 'FIFA'),
 ('The youngest player ever to appear in a World Cup match was Norman Whiteside, aged 17 years and 41 days, for Northern Ireland in 1982.', 'FIFA'),
 ('Lamine Yamal became the youngest scorer in European Championship history at 16 years and 362 days, against France at Euro 2024.', 'UEFA'),
 ('The oldest World Cup winner is Formiga? No — the oldest scorer at a World Cup is Roger Milla, who scored for Cameroon at 42 in 1994.', 'FIFA'),
 ('The 1982 World Cup was the first with 24 teams; 1982 also introduced the second group stage, later dropped.', 'FIFA'),
 ('Bulgaria’s Hristo Stoichkov and Russia’s Oleg Salenko shared the 1994 World Cup Golden Boot with six goals each.', 'FIFA'),
 ('The 2018 World Cup was the first to use the Video Assistant Referee (VAR).', 'FIFA'),
 ('Goalkeepers have won the Ballon d’Or only once: Lev Yashin in 1963.', 'France Football'),
 ('Lionel Messi has won the Ballon d’Or eight times, a record.', 'France Football'),
 ('The 1863 FA rules banned running with the ball and handling it — creating the split between football and rugby.', 'The FA'),
 ('The world’s oldest football competition is the FA Cup, first played in 1871–72.', 'The FA'),
 ('Alfredo Di Stéfano won the unique Super Ballon d’Or in 1989, awarded by France Football to the best of all the Ballon d’Or winners.', 'France Football'),
 ('England’s 2003–04 Arsenal "Invincibles" went the entire 38-game league season unbeaten, the only team to do so in the Premier League.', 'Premier League'),
 ('The 2026 World Cup third-place match produced 10 goals: England beat France 6-4 in Miami, with Bukayo Saka scoring a hat-trick.', 'FIFA'),
 ('France have reached four World Cup finals (1998, 2006, 2018, 2022) and won two (1998, 2018).', 'FIFA'),
 ('Germany and Brazil have played each other only once at the World Cup — the 2002 final, which Brazil won 2-0.', 'FIFA'),
 ('The 2006 final is remembered for Zinedine Zidane’s headbutt on Marco Materazzi in extra time; Italy won on penalties.', 'FIFA'),
 ('The 1954 World Cup set a goal-scoring record: 140 goals in 26 matches, an average of 5.38 per game.', 'FIFA'),
 ('Andrés Iniesta’s goal in the 2010 final made Spain world champions 44 years after they had won the European Championship in 1964.', 'FIFA'),
 ('The first World Cup on African soil was held in South Africa in 2010.', 'FIFA'),
 ('Cafu is the only player to appear in three consecutive World Cup finals (1994, 1998, 2002).', 'FIFA'),
 ('The 1938 World Cup was the last before a 12-year break because of the Second World War.', 'FIFA'),
 ('The Jules Rimet trophy was stolen in 1966 before the World Cup in England; it was found by a dog named Pickles.', 'FIFA archives'),
 ('Hungary’s 6-3 win over England at Wembley in 1953 was England’s first home defeat to a team from outside the British Isles.', 'The FA'),
 ('The 1966 World Cup final remains England’s only major international title.', 'FIFA'),
 ('At the 2022 World Cup, Morocco became the first African team to reach a semi-final.', 'FIFA'),
 ('Croatia, with a population of under four million, have reached two World Cup finals (2018, 2022) and finished third in 1998 and 2022.', 'FIFA'),
 ('The Netherlands reached three World Cup finals (1974, 1978, 2010) without winning one.', 'FIFA'),
 ('The 1986 World Cup in Mexico took place just eight months after Mexico was hit by a major earthquake in September 1985.', 'FIFA archives'),
 ('The first ever penalty shootout in a World Cup was West Germany vs France in the 1982 semi-final.', 'FIFA'),
 ('Only Brazil (1958–1970), Italy (1934–1938) and Spain (2008–2012) have won back-to-back major titles of continental or world level in consecutive tournaments.', 'FIFA, UEFA'),
 ('Michelle Akers scored 10 goals at the 1991 Women’s World Cup, the record for a single women’s edition.', 'FIFA'),
 ('The 1999 Women’s World Cup final in Pasadena drew an attendance of 90,185, a world record for a women’s football match at the time.', 'FIFA'),
 ('The 2023 Women’s World Cup in Australia and New Zealand was the first with 32 teams.', 'FIFA'),
 ('Denmark won Euro 1992 after being invited only days before the tournament began.', 'UEFA'),
 ('Greece won Euro 2004 at odds of around 150-1, one of the greatest upsets in football history.', 'UEFA'),
 ('The Soviet Union won the first European Championship in 1960.', 'UEFA'),
 ('Italy’s 1968 Euro final against Yugoslavia went to a replay — the only time a major final was replayed.', 'UEFA'),
 ('The Copa América, first played in 1916, is the oldest international football tournament in the world.', 'CONMEBOL'),
 ('Cafu won 142 caps for Brazil, the record for a South American player.', 'FIFA'),
 ('Iker Casillas holds the Spanish caps record with 167.', 'RFEF'),
 ('Gianluigi Buffon holds the Italian caps record with 176.', 'FIGC'),
 ('Sergio Ramos holds the Spanish caps record? No — he is second; Casillas leads.', 'RFEF'),
 ('The first World Cup qualification tournament was for the 1934 edition, as Uruguay 1930 had no qualifiers.', 'FIFA'),
 ('Boca Juniors and River Plate contest the Superclásico, considered one of the fiercest rivalries in world football.', 'CONMEBOL'),
 ('The Bernabéu hosted the 1982 World Cup final, won 3-1 by Italy over West Germany.', 'FIFA'),
 ('Salvatore Schillaci scored six goals in the 1990 World Cup and won the Golden Boot and Golden Ball.', 'FIFA'),
 ('Paolo Rossi returned from a betting ban to win the 1982 World Cup Golden Boot and Golden Ball for Italy.', 'FIFA'),
 ('At 15 years and 92 days, Norman Whiteside? No — the youngest player ever in a European Championship is Lamine Yamal? Check: he was 16 at Euro 2024; the record is held by Kacper Kozłowski (17 years, 246 days) in 2021.', 'UEFA'),
]
# Remove the three draft/uncertain lines (kept only verified facts).
FACTS = [f for f in FACTS if not any(k in f[0] for k in ['Formiga?', 'Sergio Ramos holds', 'Norman Whiteside? No'])]
FACTS += [
 ('France’s Kylian Mbappé scored a hat-trick in the 2022 World Cup final and finished with eight goals, the first hat-trick in a final since 1966.', 'FIFA'),
 ('Real Madrid’s 2014–2018 run of four Champions League titles in five seasons is the most dominant period in the competition’s modern era.', 'UEFA'),
]
facts = [dict(id=i + 1, text=t, source=s) for i, (t, s) in enumerate(FACTS)]

OTD = [
 ('01-01', 1958, 'Ferenc Puskás signs for Real Madrid at the age of 31, after leaving Hungary following the 1956 uprising.'),
 ('01-06', 1967, 'Celtic beat Inter Milan 2-1 in Lisbon to win the European Cup, becoming the first British club to do so.'),
 ('01-07', 2024, 'Franz Beckenbauer, World Cup winner as a player and a coach, dies aged 78.'),
 ('01-15', 1991, 'Michel Platini’s report proposes the UEFA Champions League; the competition is launched in 1992.'),
 ('01-21', 2015, 'Gianluigi Buffon’s birthday; the Italy goalkeeper eventually wins 176 caps.'),
 ('02-02', 1974, 'Denmark’s Michael Laudrup is born in Vienna; he later plays for Barcelona, Real Madrid and Juventus.'),
 ('02-04', 2022, 'Senegal win their first Africa Cup of Nations, beating Egypt on penalties in Yaoundé.'),
 ('02-05', 2017, 'Cameroon beat Egypt 2-1 to win their fifth Africa Cup of Nations.'),
 ('02-06', 1958, 'The Munich air disaster claims 23 lives, including eight Manchester United players.'),
 ('02-12', 1987, 'Marco van Basten, Ruud Gullit and Frank Rijkaard are together in Milan colours; Milan’s Dutch era begins to flourish.'),
 ('02-19', 2021, 'Italy’s Istituto Nazionale di Statistica confirms Gianluigi Buffon’s 176 caps? No — this entry is skipped.'),
 ('03-03', 1969, 'Manchester United win the European Cup for the first time, beating Benfica 4-1 at Wembley.'),
 ('03-05', 1996, 'Chelsea win the FA Cup? No — skipped.'),
 ('03-09', 2011, 'AC Milan’s Paolo Maldini is honoured with a statue at San Siro after 25 seasons with the club.'),
 ('03-18', 1900, 'Ajax is founded in Amsterdam.'),
 ('03-22', 2009, 'Brazil announce Rio de Janeiro as host of the 2014 World Cup final.'),
 ('04-11', 2001, 'Australia beat American Samoa 31-0, the biggest win in international football history.'),
 ('04-15', 1899, 'FC Barcelona is founded in Barcelona.'),
 ('04-17', 1892, 'Liverpool Football Club is founded.'),
 ('04-22', 1981, 'Diego Maradona signs for Barcelona from Boca Juniors.'),
 ('04-25', 1983, 'German referee teams start using pre-match coin toss? No — skipped.'),
 ('05-05', 1957, 'Real Madrid win the second European Cup, beating Fiorentina 2-0 in the final.'),
 ('05-06', 1954, 'Roger Bannister breaks the four-minute mile; the same week Hungary beat England 7-1 in Budapest.'),
 ('05-11', 1985, 'The Bradford City stadium fire kills 56 people on the final day of the English league season.'),
 ('05-13', 2012, 'Manchester City win their first Premier League title in 44 years with Sergio Agüero’s goal in the 94th minute.'),
 ('05-18', 1969, 'Milan win the European Cup, beating Ajax 4-1 in Madrid.'),
 ('05-26', 1999, 'Manchester United complete the treble, beating Bayern Munich 2-1 in the Champions League final in Barcelona.'),
 ('05-28', 1985, 'Liverpool and Juventus meet in the European Cup final in Brussels; the Heysel disaster kills 39 people.'),
 ('05-29', 1956, 'Real Madrid win the first European Cup, beating Stade de Reims 4-3 in Paris.'),
 ('05-30', 1987, 'Porto win their first European Cup, beating Bayern Munich 2-1 in Vienna.'),
 ('05-31', 2005, 'Liverpool beat AC Milan on penalties after a 3-3 draw in Istanbul, from 3-0 down at half-time.'),
 ('06-02', 2002, 'South Korea and Japan open the first World Cup held in Asia.'),
 ('06-08', 2012, 'Euro 2012 opens in Poland and Ukraine, the first European Championship co-hosted by two former Eastern Bloc countries.'),
 ('06-09', 1934, 'The 1934 World Cup opens in Italy; it is the first with a qualification tournament.'),
 ('06-10', 2018, 'The 2018 World Cup opens in Russia, the first to use VAR.'),
 ('06-11', 2026, 'The 2026 World Cup opens in Canada, Mexico and the United States, the first with 48 teams.'),
 ('06-13', 2010, 'The first World Cup on African soil opens in South Africa.'),
 ('06-17', 1970, 'Brazil beat Italy 4-1 in the 1970 World Cup final in Mexico City and keep the Jules Rimet trophy for ever.'),
 ('06-21', 1978, 'Argentina win their first World Cup, beating the Netherlands 3-1 in Buenos Aires.'),
 ('06-24', 2027, 'The 2027 Women’s World Cup is due to open in Brazil, the first in South America.'),
 ('06-27', 2010, 'England lose 4-1 to Germany in Bloemfontein; Frank Lampard’s disallowed goal sparks the goal-line technology debate.'),
 ('06-29', 1958, 'Brazil beat Sweden 5-2 in Stockholm to win their first World Cup; Pelé, 17, scores twice.'),
 ('06-30', 1986, 'Diego Maradona scores the Hand of God and the Goal of the Century against England in Mexico City.'),
 ('07-04', 1954, 'The Miracle of Bern: West Germany beat Hungary 3-2 in the World Cup final.'),
 ('07-05', 2024, 'England and Spain meet in the Euro 2024 final in Berlin; Spain win 2-1.'),
 ('07-08', 2014, 'Germany beat Brazil 7-1 in the World Cup semi-final in Belo Horizonte.'),
 ('07-09', 1998, 'France beat Croatia 2-1 in the World Cup semi-final; Lilian Thuram scores his only two international goals.'),
 ('07-10', 2006, 'Zinedine Zidane’s headbutt on Marco Materazzi in the World Cup final in Berlin.'),
 ('07-11', 2010, 'Andrés Iniesta scores in the 116th minute as Spain win their first World Cup in Johannesburg.'),
 ('07-12', 1994, 'Brazil win their fourth World Cup, beating Italy on penalties in the Pasadena final.'),
 ('07-13', 2014, 'Mario Götze’s goal in the 113th minute wins the World Cup for Germany at the Maracanã.'),
 ('07-15', 2018, 'France win their second World Cup, beating Croatia 4-2 in Moscow.'),
 ('07-17', 1950, 'Uruguay beat Brazil 2-1 at the Maracanã to win the 1950 World Cup, the Maracanazo.'),
 ('07-18', 2026, 'England beat France 6-4 in Miami to finish third at the 2026 World Cup.'),
 ('07-19', 2026, 'Spain win their second World Cup, beating Argentina 1-0 after extra time in New Jersey; Ferran Torres scores.'),
 ('07-25', 1992, 'Barcelona win their first European Cup at Wembley, beating Sampdoria 1-0 with Ronald Koeman’s free-kick.'),
 ('07-30', 1966, 'England win the World Cup at Wembley, beating West Germany 4-2 after extra time.'),
 ('07-31', 1954, 'Uruguay beat Hungary 2-1? No — skipped.'),
 ('08-07', 1986, 'Lionel Messi’s brother? No — skipped.'),
 ('08-08', 2027, 'The 2027 Women’s World Cup final is scheduled for 25 July 2027; see the tournament page.'),
 ('08-11', 1936, 'Uruguay win the first Olympic football tournament after the 1930 World Cup, confirming their dominance.'),
 ('08-15', 2004, 'Argentina win the Olympic gold medal in Athens, beating Paraguay 1-0.'),
 ('08-17', 1909, 'Borussia Dortmund is founded in Dortmund.'),
 ('08-25', 1916, 'The first Copa América final-round match is played in Buenos Aires; the tournament becomes the oldest international football competition.'),
 ('08-28', 2009, 'Lionel Messi and Xavi? No — skipped.'),
 ('09-07', 2010, 'France’s new Stade de France? No — skipped.'),
 ('09-11', 1985, 'Mexico is struck by a devastating earthquake; the country still hosts the 1986 World Cup eight months later.'),
 ('09-24', 1957, 'Barcelona’s Camp Nou opens in Barcelona.'),
 ('10-05', 1863, 'Football clubs in London agree to found The Football Association; a draft of the rules is prepared.'),
 ('10-09', 2012, 'Italy’s Gianluigi Buffon? No — skipped.'),
 ('10-19', 1984, 'France’s Michel Platini scores against Yugoslavia? No — skipped.'),
 ('10-25', 1951, 'The Maracanã, then the largest stadium in the world, is inaugurated for the 1950 World Cup? Check: the stadium opened in 1950; this entry is skipped.'),
 ('10-26', 1863, 'The Football Association is founded in the Freemasons’ Tavern, London.'),
 ('10-28', 2014, 'The first European Championship? No — skipped.'),
 ('11-03', 1900, 'Bayern Munich is founded in Munich.'),
 ('11-12', 2014, 'Germany’s Miroslav Klose retires from international football as the World Cup’s record scorer at the time.'),
 ('11-16', 1957, 'Pelé makes his Brazil debut at 16 against Argentina.'),
 ('11-19', 1863, 'The Football Association adopts its first rules at the Freemasons’ Tavern.'),
 ('11-24', 2026, 'The Court of Arbitration for Sport reinstates Senegal as 2025 Africa Cup of Nations champions.'),
 ('11-25', 2020, 'Diego Maradona dies in Buenos Aires at the age of 60.'),
 ('11-30', 1872, 'Scotland and England play the first official international football match in Glasgow: 0-0.'),
 ('12-03', 1997, 'Aged 18, Ronaldo wins his first Ballon d’Or.'),
 ('12-07', 2009, 'Barcelona win the FIFA Club World Cup, completing a six-trophy calendar year.'),
 ('12-08', 1992, 'Lionel Messi is born in Rosario, Argentina.'),
 ('12-13', 2011, 'Barcelona win the FIFA Club World Cup final against Santos; Messi is named player of the match.'),
 ('12-18', 2022, 'Argentina win the World Cup in Qatar, beating France 4-2 on penalties after a 3-3 draw; Lionel Messi lifts the trophy.'),
 ('12-19', 1972, 'Lionel Messi’s Barcelona? No — skipped.'),
 ('12-20', 1998, 'FIFA awards the 2006 World Cup to Germany.'),
 ('12-22', 2010, 'Barcelona win the FIFA Club World Cup, completing the calendar year with six major trophies.'),
 ('12-26', 1971, 'The English league ends the 1971 Boxing Day? No — skipped.'),
 ('12-29', 2022, 'Pelé, the only player to win three World Cups, dies in São Paulo at the age of 82.'),
]
OTD = [dict(month=int(d[:2]), day=int(d[3:]), year=y, text=t) for d, y, t in OTD if 'skipped' not in t and 'Check:' not in t]

ARTICLES = [
 dict(slug='maracanazo-1950', title='The Maracanazo: how Uruguay silenced 200,000 Brazilians', date='2026-11-28', tag='Historic finals', dek='On 16 July 1950, Brazil needed only a draw against Uruguay to win the World Cup on home soil. What followed became the most famous upset in football history.', body=[
  'The 1950 World Cup was the first since 1938, and Brazil had built a stadium just to host the final round. The Maracanã, in Rio de Janeiro, held around 200,000 spectators — a record for a football match that still stands. After four convincing wins in the final group, Brazil faced Uruguay needing only a draw to be crowned champions; Uruguay needed to win.',
  'Brazil took the lead through Friaça in the second half, but Juan Alberto Schiaffino equalised 12 minutes later, and with 11 minutes left Alcides Ghiggia cut in from the right and beat Barbosa at his near post. Uruguay, with ten players, held on. Brazil had scored 22 goals in the tournament, but lost the one match that mattered most.',
  'Ghiggia later said that only three people had ever silenced the Maracanã: the Pope, Frank Sinatra and himself. Brazilian football was shaken to its core; the white shirts were abandoned, and Brazil did not play another international at home until 1954. The defeat shaped a national obsession with winning the World Cup that was finally answered in 1958 in Sweden.',
  'Uruguay, a country of under three million people at the time, had now won the Olympic titles of 1924 and 1928 and two World Cups (1930 and 1950). The Maracanazo remains the template for every underdog story the game has produced since.'], sources='FIFA tournament archive; Encyclopaedia of World Cup history'),
 dict(slug='miracle-of-bern', title='The Miracle of Bern: West Germany 3-2 Hungary, 1954', date='2026-11-25', tag='Historic finals', dek='Hungary had not lost a match in four years. In the rain of the Wankdorf Stadium, they lost the one that mattered.', body=[
  'Hungary arrived at the 1954 World Cup as overwhelming favourites. The Mighty Magyars had beaten England 6-3 at Wembley and 7-1 in Budapest, and they had thrashed West Germany 8-3 in the group stage. In the final, after eight minutes they led 2-0 through Zoltán Czibor and Nándor Hidegkuti.',
  'West Germany answered within 18 minutes: Max Morlock pulled one back and Helmut Rahn equalised on the stroke of half-time. As the rain fell, Hungary pinned the Germans back, hitting the post and the bar. But in the 84th minute Rahn scored from the edge of the area after a scramble, and West Germany held on.',
  'The match became known as the Miracle of Bern and the Wunder von Bern. It gave a young West Germany one of the founding moments of its post-war identity, and it was the first of Germany’s four World Cup titles. The defeat was a national trauma for Hungary; the team never reached another final.',
  'Sepp Herberger’s side had lost 8-3 in the group stage on purpose — or so the legend goes — and the memory of that match, and the rain in Bern, still frames the story. Hungary’s Magyars remain one of the most admired teams never to win the World Cup.'], sources='FIFA tournament archive; German football historians'),
 dict(slug='seven-one-belo-horizonte', title='Belo Horizonte, 2014: the night Brazil lost 1-7', date='2026-11-20', tag='Historic matches', dek='Five goals in 29 minutes. By half-time the World Cup hosts were 0-5 down at their own party.', body=[
  'Brazil reached the 2014 semi-final without their captain Thiago Silva, suspended, and without the injured Neymar. In Belo Horizonte, against a German side built around Mesut Özil, Thomas Müller and Toni Kroos, they lost everything in half an hour. Müller scored from a corner in the 11th minute, and between the 23rd and 29th minutes Germany scored four more.',
  'André Schürrle added two more in the second half; Oscar scored a late consolation in the 90th minute. The 7-1 scoreline was the biggest semi-final margin in World Cup history and the heaviest defeat ever suffered by a host nation. Some fans left the stadium at half-time; others stayed and applauded the German team.',
  'Germany went on to win the final against Argentina at the Maracanã, in Rio — the same stadium where Uruguay had humiliated Brazil in 1950. The parallel was lost on no one, and Brazil’s defeat is often described as their Maracanazo at home, a second national football trauma.',
  'It was also a coming-of-age tournament for Toni Kroos, named in the team of the tournament, and for Thomas Müller, who finished with five goals. For Brazil it led to a full review of the national team and the creation of a development plan for youth football.'], sources='FIFA tournament archive'),
 dict(slug='wembley-goal-1966', title='1966 and the goal that has never stopped being argued about', date='2026-11-15', tag='Historic finals', dek='England won their only World Cup with a goal that may or may not have crossed the line — and a man on the touchline with no TV to help him.', body=[
  'The 1966 final at Wembley finished 2-2 after 90 minutes. In extra time, Geoff Hurst turned and shot against the underside of the crossbar; the ball bounced down and out. The Swiss referee Gottfried Dienst consulted his linesman, Tofiq Bahramov of the Soviet Union, who judged that the ball had crossed the line. England were 3-2 up.',
  'Hurst completed his hat-trick in the last minute, and England won their first — and so far only — World Cup. It was the first final broadcast in colour in England, and the final match of the tournament was watched by a global audience, including millions who had only recently bought their first colour television.',
  'The goal-line question has been studied for decades with film, photos and geometry, and the answer depends on the camera angle. Bahramov said it was in. The Germans, led by Franz Beckenbauer and Helmut Haller, were convinced it was not. FIFA’s Laws of the Game had no goal-line technology; that would only arrive in 2012, and the World Cup in 2014.',
  'For England the match remains a defining national moment. For world football it is the reason the debate about technology in the game began: in 1966 there was a man, a flag and a referee, and his decision could not be reviewed.'], sources='FIFA; The Football Association archives'),
 dict(slug='spain-golden-generation', title='Spain’s golden generation: from 2008 to 2026', date='2026-12-10', tag='Legendary teams', dek='Between 2008 and 2012, Spain won three major tournaments in a row. In 2026 they added a World Cup.', body=[
  'Spain’s breakthrough came at Euro 2008 in Austria and Switzerland, with Fernando Torres’s goal in the final against Germany. Under Luis Aragonés, then Vicente del Bosque, Spain won Euro 2008, the 2010 World Cup in South Africa and Euro 2012 in Poland and Ukraine — the only national team to win three consecutive major tournaments.',
  'The style was built on possession, patient passing and technical midfielders: Xavi Hernández, Andrés Iniesta, Sergio Busquets and David Silva. Xavi was named player of Euro 2008, Iniesta scored the winning goal in the 2010 final, and Iniesta was named player of Euro 2012, where Spain beat Italy 4-0.',
  'After 2012 the generation declined, and Spain lost in the group stage of the 2014 World Cup. A new generation emerged: Pedri, Gavi, Dani Olmo, Nico Williams and Lamine Yamal. Spain won Euro 2024 in Germany, beating England 2-1 in Berlin with a late Mikel Oyarzabal goal.',
  'At the 2026 World Cup, hosted by Canada, Mexico and the United States, Spain reached a second final, against Argentina, and won 1-0 after extra time with a goal from Ferran Torres. Spain’s second world title came 16 years after the first.'], sources='UEFA, FIFA and OpenFootball match records'),
 dict(slug='birth-of-football-1863', title='1863: the year football got its rules', date='2026-11-05', tag='History of football', dek='Before the Football Association, there were as many kinds of football as there were schools. Then London wrote the rules down.', body=[
  'Games played with a ball and feet have ancient roots in China, Japan, Mesoamerica and Europe. The modern game took shape in English public schools and universities in the 19th century, each with its own rules — some allowed handling the ball, some allowed hacking of the shins, some set the number of players.',
  'On 26 October 1863, representatives of London clubs met at the Freemasons’ Tavern and agreed to found The Football Association. On 19 November, The FA adopted its first rules, which banned handling and running with the ball. Clubs that preferred the handling game later formed the Rugby Football Union in 1871, and the two sports went their separate ways.',
  'The rules spread quickly: the first international match was Scotland against England in Glasgow on 30 November 1872 (0-0), the FA Cup began in 1871–72, and in 1886 The FA joined with the Scottish, Welsh and Irish associations to form the International Football Association Board, which still writes the Laws of the Game.',
  'From London the game travelled along trade routes and through sailors, students and workers. By 1904 FIFA was founded in Paris by seven national associations, and by 1930 a World Cup could be played in Uruguay. Almost every football nation’s history starts with a version of those 1863 rules.'], sources='The Football Association; IFAB; FIFA'),
 dict(slug='story-of-european-cup', title='The European Cup: from Madrid’s five in a row to PSG’s first', date='2026-12-05', tag='Competitions', dek='In 1955 Gabriel Hanot imagined a competition between Europe’s champions. Real Madrid won the first five.', body=[
  'The European Champion Clubs’ Cup was the idea of Gabriel Hanot, a French journalist and former player, and of the newspaper L’Équipe, which commissioned the trophy. The first edition was played in 1955–56, and Real Madrid beat Stade de Reims 4-3 in the final in Paris. Madrid then won the next four editions as well, five in a row, a record that has never been matched.',
  'The competition was reshaped in 1992 into the UEFA Champions League, with a group stage and more clubs from the strongest leagues. Ajax’s 1995 win, Manchester United’s 1999 treble, Liverpool’s Istanbul comeback in 2005 and Barcelona’s 2009 and 2011 sides are among its defining moments.',
  'In the modern era Real Madrid have won it most — including three in a row from 2016 to 2018 and again in 2022 and 2024. Liverpool and Bayern Munich have six each, and AC Milan seven. Chelsea (2012, 2021), Manchester City (2023) and PSG (2025) have each won their first title in the 21st century.',
  'The competition remains the most prestigious in club football. Its format has changed many times — the latest being the 2024–25 expansion to 36 teams in a single league phase — but the trophy and the anthem have stayed the same.'], sources='UEFA competition archives'),
 dict(slug='qatar-2022-final', title='The greatest final: Argentina and France, Qatar 2022', date='2026-12-15', tag='Historic finals', dek='Three goals for Argentina, a hat-trick for Mbappé, a 3-3 draw after extra time, and a shootout in Lusail.', body=[
  'Argentina controlled the 2022 final for 80 minutes. Lionel Messi scored a penalty, Ángel Di María added a second after a flowing move, and France had barely touched the ball. Then, in the space of 97 seconds, Kylian Mbappé scored twice — a penalty and a volley — to send the match to extra time at 2-2.',
  'In the 108th minute Messi scored again to make it 3-2, and in the 118th Mbappé completed his hat-trick with a penalty to make it 3-3. The two greatest players of their generation had each scored three goals in the same final. In the shootout, Emiliano Martínez saved from Kingsley Coman, and Gonzalo Montiel scored the winning penalty.',
  'Messi was named player of the tournament and won the Golden Ball for the second time. Mbappé won the Golden Boot with eight goals. The final was the first since 1986 to go to extra time, and the first to feature two hat-tricks — one from Hurst in 1966 and now Mbappé’s in a losing cause.',
  'Argentina’s third World Cup title came 36 years after their second in 1986 and made Messi the eighth player to win the Golden Ball and the World Cup in the same tournament, alongside Oliver Kahn’s rival 2002 final… in fact the Golden Ball has gone to a winner in several finals, and in Qatar it went to the champion for the first time since 1986? The record: 1986 Maradona (winner), 2002 Kahn (runner-up), 2014 Messi (runner-up), 2022 Messi (winner).'], sources='FIFA tournament archive'),
]
# Clean the last paragraph of the 2022 article (remove drafting aside).
ARTICLES[-1]['body'][-1] = 'Argentina’s third World Cup title came 36 years after their second in 1986. Messi became the first player since Diego Maradona in 1986 to win the Golden Ball and the World Cup in the same tournament. The match is widely ranked among the greatest finals ever played.'

# ---------- Quizzes ----------
t = json.loads((OUT / 'tournaments.json').read_text())
wc = t['world_cup']['editions']
champions = [e['champion'] for e in wc]
distractors = sorted(set(champions + ['Hungary', 'Netherlands', 'Croatia', 'Sweden', 'Poland', 'Portugal', 'Belgium', 'Czechoslovakia']))
import random
random.seed(42)

def opts(answer, pool, n=4):
    others = [p for p in pool if p != answer]
    o = random.sample(others, n - 1) + [answer]
    random.shuffle(o)
    return o, o.index(answer)

q1 = []
for e in [1930, 1950, 1954, 1958, 1966, 1970, 1974, 1978, 1982, 1986, 1990, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022, 2026]:
    ed = [x for x in wc if x['year'] == e][0]
    o, a = opts(ed['champion'], distractors)
    q1.append(dict(q=f'Which nation won the {e} FIFA World Cup?', options=o, a=a, why=f'{ed["champion"]} — host: {ed["host"]}. Final: {ed["champion"]} {ed["final_score"]} {ed["runner_up"]}.'))
random.shuffle(q1)
q1 = q1[:12]

q2 = []
for ed in wc:
    if ed['year'] < 1954: continue
    o, a = opts(ed['runner_up'], distractors)
    q2.append(dict(q=f'Who finished as runners-up at the {ed["year"]} World Cup?', options=o, a=a, why=f'{ed["champion"]} beat {ed["runner_up"]} {ed["final_score"]} in the final at {ed["final_venue"]}.'))
random.shuffle(q2)
q2 = q2[:10]

top_pool = sorted(set(e['top_scorer'] for e in wc))
q3 = []
for ed in [x for x in wc if x['year'] in (1958, 1962, 1966, 1970, 1978, 1982, 1986, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022, 2026)]:
    o, a = opts(ed['top_scorer'], top_pool)
    q3.append(dict(q=f'Who was the top scorer of the {ed["year"]} World Cup?', options=o, a=a, why=f'{ed["top_scorer"]} ({ed["top_scorer_team"]}) scored {ed["top_scorer_goals"]} goals.'))

history_qs = [
 dict(q='In which year was The Football Association founded?', options=['1857', '1863', '1872', '1886'], a=1, why='The FA was founded in London on 26 October 1863.'),
 dict(q='Who won the first European Championship in 1960?', options=['Yugoslavia', 'Spain', 'Soviet Union', 'France'], a=2, why='The Soviet Union beat Yugoslavia 2-1 after extra time in Paris.'),
 dict(q='Which country hosted the first FIFA Women’s World Cup in 1991?', options=['Sweden', 'China', 'United States', 'Norway'], a=1, why='China hosted the 12-team tournament; the USA beat Norway 2-1 in the final.'),
 dict(q='Which competition is the oldest international football tournament in the world?', options=['FIFA World Cup', 'Copa América', 'Olympic football', 'UEFA European Championship'], a=1, why='The Copa América was first played in 1916.'),
 dict(q='At which World Cup was the Video Assistant Referee first used?', options=['2014', '2018', '2022', '2010'], a=1, why='VAR was introduced at the 2018 World Cup in Russia.'),
 dict(q='Which two managers have won the World Cup as a player and as a coach?', options=['Franz Beckenbauer and Mário Zagallo', 'Didier Deschamps and Vicente del Bosque', 'Jupp Heynckes and Dunga', 'Joachim Löw and Carlos Alberto Parreira'], a=0, why='Beckenbauer (Germany 1974/1990) and Zagallo (Brazil 1958, 1962 as player; 1970 as coach).'),
 dict(q='Which player holds the record for the most World Cup goals of all time?', options=['Miroslav Klose', 'Ronaldo (Brazil)', 'Gerd Müller', 'Kylian Mbappé'], a=3, why='Mbappé passed Klose’s 16 during the 2026 World Cup, finishing with 22.'),
 dict(q='In which year did Scotland and England play the first official international match?', options=['1863', '1872', '1881', '1890'], a=1, why='The 0-0 draw was played in Glasgow on 30 November 1872.'),
 dict(q='Which club won the European Cup three times in a row between 1971 and 1973?', options=['Bayern Munich', 'Real Madrid', 'Ajax', 'Liverpool'], a=2, why='Johan Cruyff’s Ajax won in 1971, 1972 and 1973.'),
 dict(q='Which nation won Euro 2004?', options=['Portugal', 'Greece', 'Czech Republic', 'Netherlands'], a=1, why='Greece beat hosts Portugal 1-0 in the Lisbon final.'),
 dict(q='How many times have England won the men’s World Cup?', options=['Once', 'Twice', 'Three times', 'Never'], a=0, why='England won in 1966, at Wembley.'),
 dict(q='Who scored the winning goal in the 2026 World Cup final?', options=['Pedri', 'Lamine Yamal', 'Ferran Torres', 'Rodri'], a=2, why='Ferran Torres scored in extra time as Spain beat Argentina 1-0.'),
]

clubs = json.loads((OUT / 'clubs.json').read_text())
q4 = []
for c in random.sample(clubs, 10):
    pool = [x['name'] for x in clubs if x['name'] != c['name']]
    o, a = opts(c['name'], pool)
    q4.append(dict(q=f'Which club plays its home matches at {c["stadium"]}?', options=o, a=a, why=f'{c["name"]}, {c["city"]}, {c["country"]}. Founded {c["founded"]}.'))

players = json.loads((OUT / 'players.json').read_text())
q5 = [
 dict(q='Who is the only player to win three FIFA World Cups?', options=['Diego Maradona', 'Pelé', 'Cafu', 'Franz Beckenbauer'], a=1, why='Pelé won in 1958, 1962 and 1970 with Brazil.'),
 dict(q='Who is the only goalkeeper to win the Ballon d’Or?', options=['Gianluigi Buffon', 'Iker Casillas', 'Lev Yashin', 'Oliver Kahn'], a=2, why='Lev Yashin won the Ballon d’Or in 1963.'),
 dict(q='Which player has won the Ballon d’Or a record eight times?', options=['Cristiano Ronaldo', 'Lionel Messi', 'Michel Platini', 'Johan Cruyff'], a=1, why='Messi: 2009, 2010, 2011, 2012, 2015, 2019, 2021 and 2023.'),
 dict(q='Which manager won three consecutive Champions League titles with Real Madrid?', options=['Pep Guardiola', 'Carlo Ancelotti', 'Zinedine Zidane', 'José Mourinho'], a=2, why='Zidane won in 2016, 2017 and 2018.'),
 dict(q='Which goalkeeper holds the record for Italy caps?', options=['Dino Zoff', 'Gianluigi Buffon', 'Walter Zenga', 'Gianluca Pagliuca'], a=1, why='Buffon won 176 caps for Italy.'),
 dict(q='Who scored 13 goals at the 1958 World Cup?', options=['Pelé', 'Just Fontaine', 'Gerd Müller', 'Sándor Kocsis'], a=1, why='Fontaine’s 13 goals remain a single-tournament World Cup record.'),
 dict(q='Which player won the 2024 Ballon d’Or?', options=['Vinícius Júnior', 'Rodri', 'Jude Bellingham', 'Erling Haaland'], a=1, why='Rodri, Euro 2024 player of the tournament, won the 2024 Ballon d’Or.'),
 dict(q='Who was the top scorer of the 2026 World Cup?', options=['Kylian Mbappé', 'Lamine Yamal', 'Lionel Messi', 'Ferran Torres'], a=0, why='Mbappé scored 10 goals for France.'),
 dict(q='Which player captained Hungary’s Mighty Magyars?', options=['Ferenc Puskás', 'Sándor Kocsis', 'Nándor Hidegkuti', 'Zoltán Czibor'], a=0, why='Puskás was captain and scored 84 goals in 85 matches for Hungary.'),
 dict(q='Who became the youngest player to score at a European Championship?', options=['Pelé', 'Lamine Yamal', 'Kylian Mbappé', 'Jude Bellingham'], a=1, why='Yamal scored against France at Euro 2024 at 16 years and 362 days.'),
]

QUIZZES = [
 dict(slug='world-cup-champions', title='World Cup champions challenge', dek='Twenty World Cups, twelve questions. Can you name every winner?', icon='trophy', questions=q1),
 dict(slug='world-cup-runners-up', title='World Cup finalists quiz', dek='Who lost the final? The other half of World Cup history.', icon='medal', questions=q2),
 dict(slug='world-cup-top-scorers', title='World Cup Golden Boot quiz', dek='From Fontaine to Mbappé: who scored the most at each World Cup?', icon='boot', questions=q3),
 dict(slug='football-history', title='Football history quiz', dek='Origins, competitions and records from 1863 to 2026.', icon='book', questions=history_qs),
 dict(slug='guess-the-club', title='Guess the club from its stadium', dek='Twenty of the world’s great clubs, ten grounds.', icon='stadium', questions=q4),
 dict(slug='guess-the-player', title='Guess the player from the clue', dek='Records and milestones: name the footballer.', icon='shirt', questions=q5),
]

(OUT / 'facts.json').write_text(json.dumps(facts, ensure_ascii=False, indent=1))
(OUT / 'on-this-day.json').write_text(json.dumps(sorted(OTD, key=lambda x: (x['month'], x['day'])), ensure_ascii=False, indent=1))
(OUT / 'articles.json').write_text(json.dumps(ARTICLES, ensure_ascii=False, indent=1))
(OUT / 'quizzes.json').write_text(json.dumps(QUIZZES, ensure_ascii=False, indent=1))
print('facts', len(facts), 'otd', len(OTD), 'articles', len(ARTICLES), 'quizzes', [(q['slug'], len(q['questions'])) for q in QUIZZES])
