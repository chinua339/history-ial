# Question source for the History IAL recall quiz.
# Each helper adds one question tied to an evidence-bank card id.
#   Y(card, cue, year)                 year answer; MCQ distractors generated from nearby years
#   M(card, cue, answer, [3 wrong])    answer that needs a month or a short phrase (typed checks exact text)
#   N(card, cue, answer, [3 wrong], accept=[...])  name or term; typed answers matched against accept
#   X(card, cue, number, [3 wrong], unit="")       number; typed answers matched numerically
#   E(card, cue, answer, [3 wrong])    meaning/significance; MCQ or self-marked flashcard only
# Cues give as little as possible: the event, person or term, never the surrounding explanation.

Q = []

def _add(kind, card, cue, a, wrong=None, **kw):
    Q.append(dict(kind=kind, card=card, q=cue, a=a, wrong=wrong or [], **kw))

def Y(card, cue, year, **kw): _add("year", card, cue, year, **kw)
def M(card, cue, a, wrong, **kw): _add("month", card, cue, a, wrong, **kw)
def N(card, cue, a, wrong, accept=None, **kw): _add("name", card, cue, a, wrong, accept=accept or [], **kw)
def X(card, cue, a, wrong, unit="", **kw): _add("number", card, cue, a, wrong, unit=unit, **kw)
def E(card, cue, a, wrong, **kw): _add("meaning", card, cue, a, wrong, **kw)

# ---------------- BRITAIN ----------------
# Background and 1964
Y("B01", "NHS begins", 1948)
N("B01", "Prime Minister, 1945–51", "Clement Attlee", ["Winston Churchill", "Hugh Gaitskell", "Anthony Eden"], accept=["attlee"])
Y("B02", "“Never had it so good”", 1957)
N("B02", "“Never had it so good”", "Harold Macmillan", ["Anthony Eden", "Alec Douglas-Home", "Rab Butler"], accept=["macmillan"])
X("B03", "British manufactured export volume growth, 1953–early 1964", 48, [120, 200, 15], unit="%")
E("B04", "The “stop” in stop-go", "Higher taxes, interest rates or spending restraint to cut demand",
  ["Tax cuts to boost spending and growth", "Devaluing the pound to make exports cheaper", "A statutory freeze on wages and prices"])
N("B05", "Chancellor behind the pre-election boom Budget, 1963", "Reginald Maudling", ["Selwyn Lloyd", "Rab Butler", "Iain Macleod"], accept=["maudling"])
Y("B05", "Maudling’s tax-cutting Budget", 1963)
Y("B06", "Night of the Long Knives", 1962)
X("B06", "Night of the Long Knives: Cabinet ministers dismissed", 7, [3, 5, 12])
Y("B07", "Vassall convicted", 1962)
N("B07", "Admiralty clerk convicted of spying for the USSR", "John Vassall", ["John Profumo", "Kim Philby", "George Blake"], accept=["vassall"])
Y("B08", "Profumo resigns", 1963)
N("B08", "Profumo’s post", "Secretary of State for War", ["Home Secretary", "Foreign Secretary", "Minister of Defence"], accept=["war secretary", "secretary for war", "secretary of state for war"])
N("B09", "Macmillan’s successor as Prime Minister", "Alec Douglas-Home", ["Rab Butler", "Edward Heath", "Lord Hailsham"], accept=["douglas-home", "douglas home", "home", "alec douglas home"])
Y("B09", "Douglas-Home becomes Prime Minister", 1963)
Y("B10", "Resale Prices Act", 1964)
N("B10", "Minister behind the Resale Prices Act", "Edward Heath", ["Reginald Maudling", "Iain Macleod", "Alec Douglas-Home"], accept=["heath", "ted heath"])
N("B11", "Tried and failed to remove Clause IV", "Hugh Gaitskell", ["Harold Wilson", "Clement Attlee", "George Brown"], accept=["gaitskell"])
E("B11", "Clause IV", "Labour’s constitutional commitment to common ownership",
  ["Labour’s pledge of unilateral nuclear disarmament", "The TUC’s right to nominate Labour candidates", "Labour’s promise to abolish grammar schools"])
Y("B12", "Labour conference backs unilateral nuclear disarmament", 1960)
Y("B12", "Gaitskell dies", 1963)
Y("B13", "Wilson becomes Labour leader", 1963)
E("B13", "“White heat”", "Scientific and technological modernisation",
  ["Nationalising every major industry", "Joining the EEC", "Abolishing the House of Lords"])
Y("B14", "Wilson first becomes Prime Minister", 1964)
X("B14", "1964 election: Labour majority", 4, [2, 14, 30], unit="seats")
X("B14", "1964 election: Labour seats", 317, [304, 363, 301])
X("B14", "1964 election: Labour vote share", 44, [48, 40, 37], unit="%")
X("B14", "1964 election: Liberal vote share", 11, [6, 19, 8], unit="%")
X("B14", "1959 election: Conservative majority", 100, [49, 21, 144], unit="seats")

# Governing 1964–66
N("B16", "Foreign Secretary who lost the Leyton by-election", "Patrick Gordon Walker", ["Michael Stewart", "George Brown", "Richard Crossman"], accept=["gordon walker", "gordon-walker"])
Y("B16", "Leyton by-election", 1965)
X("B16", "Labour majority after Leyton", 2, [3, 1, 6], unit="seats")
Y("B17", "Steel renationalised", 1967)
N("B18", "Head of the Department of Economic Affairs", "George Brown", ["James Callaghan", "Anthony Crosland", "Roy Jenkins"], accept=["brown"])
N("B18", "Chancellor, 1964–67", "James Callaghan", ["George Brown", "Roy Jenkins", "Denis Healey"], accept=["callaghan", "jim callaghan"])
N("B19", "Central figure in Wilson’s kitchen cabinet", "Marcia Williams", ["Barbara Castle", "Jennie Lee", "Shirley Williams"], accept=["marcia williams", "marcia"])
N("B20", "Employment and Productivity Secretary from 1968", "Barbara Castle", ["Roy Jenkins", "Richard Crossman", "George Brown"], accept=["castle"])
Y("B20", "Crosland becomes Education Secretary", 1965)
X("B21", "Inherited balance-of-payments deficit, 1964", 800, [400, 550, 1200], unit="£ million")
X("B21", "Fixed rate defended 1964–67: £1 = $…", 2.80, [2.40, 3.00, 2.00])
Y("B21", "Previous Labour devaluation", 1949)
E("B22", "Bank of England buying pounds with its reserves", "Supported sterling but drained foreign-currency reserves",
  ["Cut imports by making them dearer", "Raised interest rates automatically", "Ended the fixed exchange rate"])
E("B23", "Wilson and Vietnam", "Refused British troops but avoided a public break with the US",
  ["Sent a small British combat force", "Publicly condemned the US war", "Cut US access to British bases"])
X("B24", "Import surcharge at introduction", 15, [10, 5, 25], unit="%")
X("B52", "Import surcharge from April 1965", 10, [15, 5, 20], unit="%")
Y("B52", "Import surcharge removed", 1966)
Y("B25", "Ministry of Technology created", 1964)
N("B40", "First Minister of Technology", "Frank Cousins", ["Tony Benn", "George Brown", "Richard Crossman"], accept=["cousins"])
Y("B25", "National Plan published", 1965)
X("B38", "National Plan growth target", 4, [2, 6, 8], unit="% a year")
Y("B26", "National Board for Prices and Incomes", 1965)
Y("B44", "Prices and Incomes Act", 1966)
Y("B27", "Prescription charges abolished", 1965)
Y("B51", "Prescription charges reintroduced", 1968)
Y("B28", "First Race Relations Act", 1965)
N("B28", "Body created by the 1965 Race Relations Act", "Race Relations Board", ["Commission for Racial Equality", "Equal Opportunities Commission", "Community Relations Commission"], accept=["race relations board"])

# 1966 election
Y("B30", "Heath elected Conservative leader", 1965)
N("B30", "Conservative manifesto, 1966", "Action Not Words", ["A Better Tomorrow", "Time for Decision", "Let Us Work Together"], accept=["action not words"])
Y("B31", "Hull by-election", 1966)
X("B33", "1966 election: Labour majority", 96, [30, 46, 100], unit="seats")
X("B33", "1966 election: Labour seats", 363, [317, 330, 288])
X("B33", "1966 election: Labour vote share", 48, [44, 52, 42], unit="%")
N("B42", "Strike, May–July 1966", "Seamen", ["Miners", "Dockers", "Car workers"], accept=["seamen", "seamens strike", "seamen strike", "national union of seamen", "nus"])
Y("B42", "Seamen’s strike", 1966)

# Clarifications
Y("B34", "Macmillan’s first EEC application", 1961)
Y("B34", "First de Gaulle veto", 1963)
N("B34", "Led Britain’s 1961–63 EEC negotiations", "Edward Heath", ["Harold Macmillan", "Rab Butler", "Reginald Maudling"], accept=["heath", "ted heath"])
Y("B36", "Bank of England nationalised", 1946)

# Economy and crises
N("B37", "Argued growth could pay for welfare without abolishing capitalism", "Anthony Crosland", ["Roy Jenkins", "Tony Benn", "Michael Foot"], accept=["crosland", "tony crosland"])
E("B41", "Keeping £1 at $2.80", "Made exports dearer abroad and imports relatively cheap",
  ["Made exports cheaper abroad", "Automatically cut inflation to zero", "Ended pressure on the reserves"])
X("B43", "Bank Rate in the July 1966 squeeze", 7, [5, 8, 10], unit="%")
X("B45", "July 1966 wage and price standstill", 6, [3, 12, 18], unit="months")
Y("B46", "National Plan abandoned", 1966)
Y("B47", "Suez Canal closed by Arab–Israeli war", 1967)
Y("B48", "Devaluation", 1967)
X("B48", "After devaluation: £1 = $…", 2.40, [2.80, 2.00, 2.60])
X("B48", "Bank Rate with devaluation", 8, [7, 6, 10], unit="%")
E("B49", "“The pound in your pocket”", "Wilson’s claim that devaluation had not cut the pound’s value at home",
  ["Jenkins’s promise of income-tax cuts", "Heath’s attack on Labour’s record", "Callaghan’s refusal to devalue"])
N("B49", "Chancellor after devaluation", "Roy Jenkins", ["Denis Healey", "Anthony Crosland", "George Brown"], accept=["jenkins"])
N("B49", "Callaghan’s post after devaluation", "Home Secretary", ["Foreign Secretary", "Defence Secretary", "Secretary of State for Economic Affairs"], accept=["home secretary", "home office"])
Y("B51", "Raising the leaving age to 16 actually took effect", 1972)
Y("B53", "Balance of payments back in surplus", 1969)
X("B53", "Surplus claimed for 1969–70", 550, [800, 250, 1000], unit="£ million")
Y("B54", "Accelerated East of Suez withdrawal announced", 1968)
Y("B54", "Planned completion of withdrawal from East of Suez", 1971)

# Union reform 1968–69
Y("B55", "Fair Deal at Work", 1968)
N("B55", "Conservative opposition’s union-reform document, 1968", "Fair Deal at Work", ["In Place of Strife", "A Better Tomorrow", "The Right Approach"], accept=["fair deal at work"])
Y("B56", "In Place of Strife", 1969)
N("B56", "Author of In Place of Strife", "Barbara Castle", ["Roy Jenkins", "James Callaghan", "Richard Crossman"], accept=["castle"])
N("B58", "Led Cabinet opposition to In Place of Strife", "James Callaghan", ["Richard Crossman", "Michael Foot", "Roy Jenkins"], accept=["callaghan", "jim callaghan"])
X("B57", "In Place of Strife: pause in serious unofficial disputes", 28, [14, 60, 90], unit="days")
E("B59", "How In Place of Strife ended", "A TUC undertaking to help settle disputes replaced the compulsory powers",
  ["Parliament passed it after a Labour rebellion", "Heath’s government enacted it in 1971", "The courts struck it down"])

# Permissive reforms and censorship
Y("B61", "Jenkins becomes Home Secretary", 1965)
Y("B62", "Hanging for murder suspended", 1965)
Y("B62", "Abolition of hanging made permanent", 1969)
N("B62", "MP behind the 1965 abolition bill", "Sydney Silverman", ["Leo Abse", "David Steel", "Roy Jenkins"], accept=["silverman"])
Y("B63", "Sexual Offences Act", 1967)
N("B63", "Sponsor of the Sexual Offences Act", "Leo Abse", ["David Steel", "Sydney Silverman", "Roy Jenkins"], accept=["abse"])
X("B63", "Sexual Offences Act: minimum age", 21, [16, 18, 25], unit="years")
Y("B64", "Abortion Act", 1967)
N("B64", "Sponsor of the Abortion Act", "David Steel", ["Leo Abse", "Sydney Silverman", "Roy Jenkins"], accept=["steel"])
X("B64", "Abortion Act: doctors whose agreement was required", 2, [1, 3, 4])
Y("B65", "Family Planning Act", 1967)
Y("B66", "Theatres Act", 1968)
N("B66", "Office whose prior censorship of plays ended in 1968", "Lord Chamberlain", ["Home Secretary", "Lord Chancellor", "British Board of Film Censors"], accept=["lord chamberlain"])
Y("B67", "Divorce Reform Act passed", 1969)
Y("B67", "Divorce Reform Act in force", 1971)
E("B67", "Single ground for divorce after the 1969 Act", "Irretrievable breakdown of the marriage",
  ["Adultery only", "Cruelty or desertion", "Mutual consent after one year"])
X("B67", "Separation without consent to prove breakdown", 5, [2, 3, 7], unit="years")
Y("B112", "Obscene Publications Act", 1959)
Y("B112", "Lady Chatterley trial", 1960)
N("B112", "Publisher acquitted over Lady Chatterley’s Lover", "Penguin", ["Faber", "Jonathan Cape", "Hutchinson"], accept=["penguin", "penguin books"])
E("B112", "Defence created by the 1959 Act", "Public good, including literary merit",
  ["Freedom of the press", "Private circulation only", "Approval by the Lord Chamberlain"])
Y("B113", "That Was the Week That Was begins", 1962)
N("B113", "Presenter of TW3", "David Frost", ["Peter Cook", "Robin Day", "Malcolm Muggeridge"], accept=["frost"])
Y("B114", "Clean-Up TV campaign", 1964)
Y("B114", "National Viewers’ and Listeners’ Association", 1965)
N("B114", "Founder of Clean-Up TV", "Mary Whitehouse", ["Lord Longford", "Malcolm Muggeridge", "Barbara Castle"], accept=["whitehouse"])

# World role
Y("B69", "British withdrawal from Aden", 1967)
Y("B70", "Rhodesian UDI", 1965)
N("B70", "Declared Rhodesian UDI", "Ian Smith", ["Robert Mugabe", "Joshua Nkomo", "Kenneth Kaunda"], accept=["smith"])
E("B70", "Wilson’s response to UDI", "Sanctions, with military force ruled out",
  ["Military intervention", "Recognition of the Smith regime", "Immediate expulsion from the UN"])
N("B70", "Subject of the Tiger and Fearless talks", "Rhodesia", ["Aden", "The EEC", "Vietnam"], accept=["rhodesia", "rhodesian udi"])
N("B71", "Defence Secretary, 1964–70", "Denis Healey", ["Roy Jenkins", "George Brown", "Michael Stewart"], accept=["healey"])
Y("B71", "TSR-2 cancelled", 1965)
N("B71", "US aircraft order cancelled in 1968", "F-111", ["Phantom", "TSR-2", "Concorde"], accept=["f-111", "f111", "f 111"])
N("B72", "Submarine nuclear deterrent Wilson retained", "Polaris", ["Trident", "Skybolt", "Blue Streak"], accept=["polaris"])
Y("B72", "Nassau agreement on Polaris", 1962, src="Chapter 05")
Y("B72", "First Polaris submarine commissioned", 1967, src="Chapter 05")
X("B72", "Polaris submarines built after Wilson’s cancellation", 4, [3, 5, 6], src="Chapter 05")
Y("B73", "Wilson’s EEC application", 1967)
N("B73", "Vetoed Britain’s 1963 and 1967 EEC bids", "Charles de Gaulle", ["Georges Pompidou", "Konrad Adenauer", "Jean Monnet"], accept=["de gaulle", "degaulle", "gaulle"])
Y("B74", "Powell’s Birmingham immigration speech", 1968)
N("B74", "Dismissed Powell from the Shadow Cabinet", "Edward Heath", ["Iain Macleod", "Alec Douglas-Home", "Reginald Maudling"], accept=["heath", "ted heath"])

# 1970 election
N("B75", "Conservative policy meeting before the 1970 election", "Selsdon Park", ["Chequers", "Blackpool", "Brighton"], accept=["selsdon", "selsdon park"])
Y("B75", "Selsdon Park meeting", 1970)
Y("B76", "Heath becomes Prime Minister", 1970)
X("B76", "1970 election: Conservative majority", 30, [4, 43, 96], unit="seats")
X("B76", "1970 election: Conservative vote share", 46, [43, 49, 41], unit="%")

# Heath 1970–74
Y("B78", "Rolls-Royce aero-engines nationalised", 1971)
N("B78", "Shipyard workers’ work-in", "Upper Clyde Shipbuilders", ["Harland and Wolff", "Swan Hunter", "Cammell Laird"], accept=["upper clyde", "ucs", "upper clyde shipbuilders"])
Y("B78", "Upper Clyde U-turn", 1972)
Y("B79", "Industrial Relations Act", 1971)
N("B79", "Court created by the Industrial Relations Act", "National Industrial Relations Court", ["ACAS", "Restrictive Practices Court", "TUC Disputes Committee"], accept=["nirc", "national industrial relations court"])
E("B80", "TUC tactic against the Industrial Relations Act", "Told unions not to register",
  ["Called a general strike", "Took the Act to the European Court", "Supported registration to win immunities"])
Y("B81", "Pentonville Five jailed", 1972)
N("B81", "Occupation of the Pentonville Five", "Dockers", ["Miners", "Car workers", "Seamen"], accept=["dockers", "dock workers", "dock shop stewards", "dockworkers"])
Y("B82", "First national miners’ strike under Heath", 1972)
N("B82", "Coke depot closed by flying pickets in 1972", "Saltley", ["Orgreave", "Cortonwood", "Grunwick"], accept=["saltley", "saltley gate"])
N("B83", "Chancellor of the “dash for growth”", "Anthony Barber", ["Iain Macleod", "Reginald Maudling", "Denis Healey"], accept=["barber"])
Y("B83", "Dash-for-growth Budget", 1972)
X("B83", "Unemployment exceeded, 1971–72", 1, [0.5, 2, 3], unit="million")
Y("B84", "Sterling floated", 1972)
Y("B85", "Heath’s statutory pay and price standstill", 1972)
N("B85", "Bodies running later stages of Heath’s incomes policy", "Pay Board and Price Commission", ["National Board for Prices and Incomes", "ACAS", "NEDC"], accept=["pay board and price commission", "pay board", "price commission"])
Y("B86", "Britain joins the EEC", 1973)
Y("B86", "European Communities Act", 1972)
N("B86", "French President who backed British entry", "Georges Pompidou", ["Charles de Gaulle", "Valéry Giscard d’Estaing", "François Mitterrand"], accept=["pompidou"])
N("B86", "Led Labour MPs voting for entry, October 1971", "Roy Jenkins", ["Michael Foot", "Tony Benn", "James Callaghan"], accept=["jenkins"])
X("B86", "Labour MPs voting for entry, October 1971", 69, [29, 112, 140], src="Chapter 06")
Y("B87", "Oil shock begins", 1973)
E("B87", "Miners’ action, November 1973", "Overtime ban",
  ["All-out national strike", "Work-in at the pits", "Flying pickets at Saltley"])
Y("B87", "Three-day week", 1974)
N("B89", "Education Secretary, 1970–74", "Margaret Thatcher", ["Keith Joseph", "Edward Boyle", "Anthony Crosland"], accept=["thatcher"])
Y("B115", "Free milk withdrawn for 7–11 year olds", 1971)
N("B115", "“Milk snatcher”", "Margaret Thatcher", ["Keith Joseph", "Anthony Barber", "Edward Heath"], accept=["thatcher"])

# 1974 elections (months needed)
M("B88", "“Who governs Britain?” election", "February 1974", ["October 1974", "June 1970", "March 1974"])
M("B90", "Election giving Labour a majority of three", "October 1974", ["February 1974", "March 1974", "May 1979"])
X("B88", "February 1974: Labour seats", 301, [297, 319, 288])
X("B88", "February 1974: Conservative seats", 297, [301, 330, 277])
X("B88", "February 1974: Liberal vote share", 19, [11, 8, 25], unit="%")
X("B88", "February 1974: Liberal seats", 14, [6, 30, 52])
E("B88", "February 1974: votes versus seats", "Conservatives won slightly more votes; Labour won more seats",
  ["Labour won more votes and more seats", "Conservatives won more votes and more seats", "Liberals came second in votes"])
N("B88", "Liberal leader in talks with Heath, March 1974", "Jeremy Thorpe", ["David Steel", "Jo Grimond", "David Owen"], accept=["thorpe"])
X("B90", "October 1974: Labour seats", 319, [301, 330, 363])
X("B90", "October 1974: Labour majority", 3, [4, 17, 30], unit="seats")
X("B90", "October 1974: Labour vote share", 39, [37, 43, 35], unit="%")

# Wilson and Callaghan 1974–76
N("B91", "Chancellor, 1974–79", "Denis Healey", ["Roy Jenkins", "Anthony Crosland", "Edmund Dell"], accept=["healey"])
N("B91", "Employment Secretary from 1974", "Michael Foot", ["Barbara Castle", "Tony Benn", "Albert Booth"], accept=["foot"])
N("B91", "Foreign Secretary, 1974–76", "James Callaghan", ["Denis Healey", "Anthony Crosland", "Roy Jenkins"], accept=["callaghan", "jim callaghan"])
N("B91", "Home Secretary, 1974–76", "Roy Jenkins", ["Merlyn Rees", "James Callaghan", "Michael Foot"], accept=["jenkins"])
Y("B92", "Thatcher becomes Conservative leader", 1975)
Y("B92", "Callaghan becomes Prime Minister", 1976)
N("B105", "Callaghan’s opponent in the final leadership ballot", "Michael Foot", ["Denis Healey", "Roy Jenkins", "Tony Benn"], accept=["foot"])
Y("B93", "Social Contract begins", 1974)
E("B93", "The Social Contract", "Union-friendly laws and social policy in return for voluntary wage restraint",
  ["A statutory wage freeze enforced by courts", "Union ballots before every strike", "Nationalisation of the top 25 firms"])
N("B94", "1974 Act repealing the Industrial Relations Act", "Trade Union and Labour Relations Act", ["Employment Protection Act", "Trade Union Act", "Employment Act"], accept=["trade union and labour relations act", "tula", "tulra"])
N("B95", "Conciliation service operating from 1974", "ACAS", ["NIRC", "NBPI", "NEDC"], accept=["acas"])
Y("B95", "Employment Protection Act", 1975)
N("B96", "Moved from Industry to Energy, 1975", "Tony Benn", ["Michael Foot", "Eric Heffer", "Barbara Castle"], accept=["benn"])
X("B96", "Benn’s proposal: nationalise the top … firms", 25, [10, 50, 100])
X("B97", "Healey’s top income-tax rate", 83, [75, 98, 60], unit="%")
N("B98", "TGWU leader behind the flat pay limit", "Jack Jones", ["Hugh Scanlon", "Joe Gormley", "Len Murray"], accept=["jones", "jack jones"])
X("B98", "Flat weekly pay limit, 1975", 6, [4, 8, 10], unit="£")
Y("B98", "TUC accepts Jack Jones’s flat pay limit", 1975)
X("B99", "Inflation peak, 1975", 27, [15, 19, 35], unit="%")
X("B100", "Pay guideline, 1977–78", 10, [5, 6, 15], unit="%")
N("B100", "National strike, November 1977–January 1978", "Firefighters", ["Miners", "Lorry drivers", "Ford workers"], accept=["firefighters", "firemen", "fire brigades", "fire brigades union", "fbu"])

# Europe and the IMF
N("B102", "Led the EEC renegotiation", "James Callaghan", ["Harold Wilson", "Roy Jenkins", "Denis Healey"], accept=["callaghan", "jim callaghan"])
E("B103", "Wilson’s device for a divided Cabinet in 1975", "Suspended collective Cabinet responsibility",
  ["Sacked the anti-Market ministers", "Made the vote a free vote of MPs only", "Postponed the referendum indefinitely"])
N("B103", "Leading Labour ministers for No, 1975", "Michael Foot and Tony Benn", ["Roy Jenkins and Shirley Williams", "Denis Healey and James Callaghan", "Anthony Crosland and David Owen"], accept=["foot and benn", "benn and foot"])
Y("B104", "EEC referendum", 1975)
X("B104", "EEC referendum: Yes vote", 67, [52, 58, 75], unit="%")
Y("B105", "Wilson announces his retirement", 1976)
N("B106", "“The party is over”", "Anthony Crosland", ["Denis Healey", "James Callaghan", "Roy Jenkins"], accept=["crosland", "tony crosland"])
Y("B106", "“The party is over”", 1975)
Y("B108", "IMF agreement", 1976)
X("B108", "IMF facility agreed", 3.9, [2.3, 5.0, 1.5], unit="$ billion")
E("B110", "Callaghan’s 1976 conference speech", "Governments could no longer spend their way out of recession",
  ["Britain would leave the IMF scheme", "Wages would be frozen by law", "The pound would be devalued again"])
E("B111", "Share of the IMF facility actually drawn", "About two-thirds",
  ["All of it", "About a tenth", "None of it"])

# ---------------- RUSSIA ----------------
E("R01", "Majority of Russia’s population, 1917", "Peasants",
  ["Industrial workers", "Soldiers", "Middle-class professionals"])
N("R03", "Russia’s main allies in 1914", "Britain and France", ["Germany and Austria-Hungary", "Japan and the USA", "Italy and Turkey"], accept=["britain and france", "france and britain"])
E("R04", "Lenin’s vanguard party", "Disciplined revolutionaries leading the proletariat",
  ["A mass party open to all workers", "A peasant party based on land reform", "A parliamentary coalition of socialists"])
N("R05", "Party with the strongest peasant support, 1917", "Socialist Revolutionaries", ["Bolsheviks", "Mensheviks", "Kadets"], accept=["srs", "sr", "socialist revolutionaries", "socialist revolutionary party"])
N("R05", "Marxist wing more willing to work with non-socialists", "Mensheviks", ["Bolsheviks", "Left SRs", "Kadets"], accept=["mensheviks", "menshevik"])
M("R06", "Revolution in which the Tsar abdicated", "February 1917", ["October 1917", "July 1917", "January 1918"])
M("R09", "Revolution overthrowing the Provisional Government", "October 1917", ["February 1917", "July 1917", "January 1918"])
N("R06", "Abdicated in 1917", "Nicholas II", ["Alexander III", "Grand Duke Michael", "Alexander Kerensky"], accept=["nicholas", "nicholas ii", "tsar nicholas", "nicholas 2"])
E("R07", "Dual power", "Provisional Government shared authority with the soviets",
  ["Lenin and Trotsky jointly led the Bolsheviks", "Tsar and Duma ruled together", "Red and White armies divided the country"])
N("R08", "Issued Order No. 1", "Petrograd Soviet", ["Provisional Government", "Bolshevik Central Committee", "Duma Military Commission"], accept=["petrograd soviet"])
Y("R08", "Order No. 1", 1917)
N("R09", "Chaired the Petrograd Soviet in October 1917", "Leon Trotsky", ["Lenin", "Kamenev", "Zinoviev"], accept=["trotsky"])
N("R09", "Body that organised the October seizure", "Military Revolutionary Committee", ["Cheka", "Sovnarkom", "Politburo"], accept=["military revolutionary committee", "mrc"])
N("R11", "Council of People’s Commissars", "Sovnarkom", ["Politburo", "Orgburo", "Narkompros"], accept=["sovnarkom"])
N("R11", "Chairman of Sovnarkom, 1917", "Lenin", ["Trotsky", "Stalin", "Kamenev"], accept=["lenin"])
Y("R14", "Land Decree", 1917)
E("R14", "Land Decree", "Abolished landlords’ ownership; peasants kept cultivating the land",
  ["Created large state farms immediately", "Returned land to landlords for compensation", "Gave peasants full private ownership"])
Y("R15", "Constituent Assembly elections", 1917)
N("R15", "Largest grouping in the Constituent Assembly", "Socialist Revolutionaries", ["Bolsheviks", "Mensheviks", "Kadets"], accept=["srs", "sr", "socialist revolutionaries"])
Y("R16", "Constituent Assembly dispersed", 1918)
X("R16", "Sittings of the Constituent Assembly", 1, [2, 5, 30])
N("R17", "Bolsheviks’ coalition partners in Sovnarkom", "Left SRs", ["Mensheviks", "Kadets", "Right SRs"], accept=["left srs", "left sr", "left socialist revolutionaries"])
E("R17", "Why the Left SRs left the government", "They opposed the Brest-Litovsk peace",
  ["They lost the Constituent Assembly election", "Lenin expelled them over the Land Decree", "They joined the Whites"])
Y("R18", "Armistice with the Central Powers", 1917)
Y("R18", "Treaty of Brest-Litovsk", 1918)
E("R19", "Why Lenin accepted Brest-Litovsk", "Survival of the regime outweighed huge losses",
  ["Germany offered generous terms", "The Allies demanded it", "The Constituent Assembly voted for it"])

# Lenin's control
Y("R21", "Civil War begins", 1918)
N("R21", "Organised the Red Army", "Leon Trotsky", ["Lenin", "Stalin", "Dzerzhinsky"], accept=["trotsky"])
E("R21", "Political commissars", "Party officials checking the loyalty of former imperial officers",
  ["Elected soldiers’ committees", "Foreign advisers to the Red Army", "Ministers in Sovnarkom"])
Y("R21", "Main White armies defeated", 1920)
Y("R22", "Cheka founded", 1917)
N("R22", "First head of the Cheka", "Felix Dzerzhinsky", ["Genrikh Yagoda", "Lavrenti Beria", "Nikolai Yezhov"], accept=["dzerzhinsky", "dzerzhinskii"])
Y("R22", "Red Terror escalates", 1918)
E("R23", "Politburo", "A Communist Party body",
  ["A state body", "An army command", "A soviet assembly"])
E("R23", "Sovnarkom", "The state government",
  ["A Communist Party body", "The secret police", "An elected soviet assembly"])
Y("R24", "Permanent Politburo established", 1919)
E("R24", "Democratic centralism", "Discussion first, then binding unity once decided",
  ["Free elections between parties", "Local soviets overruling the centre", "Decisions by referendum"])
Y("R25", "Kronstadt rising", 1921)
Y("R25", "New Economic Policy", 1921)
Y("R25", "Ban on factions", 1921)
N("R25", "Congress that banned factions", "Tenth", ["Eighth", "Twelfth", "Fifteenth"], accept=["tenth", "10th", "10"])
E("R25", "What replaced grain requisitioning under the NEP", "A tax, with peasants free to sell surplus",
  ["Collective farms", "Fixed state prices with no private trade", "Grain imports from abroad"])
Y("R26", "USSR formed", 1922)
Y("R26", "First Union Constitution", 1924)
E("R26", "Republics’ formal right under the 1924 Constitution", "To secede from the Union",
  ["To control their own armies", "To run their own foreign policy", "To ban the Communist Party"])

# Stalin
Y("R27", "Stalin becomes General Secretary", 1922)
E("R27", "Nomenklatura", "Lists of key posts and Party-approved candidates for them",
  ["The Party’s official history", "The secret police’s list of enemies", "Elected soviet delegates"])
Y("R28", "Lenin dies", 1924)
N("R28", "Stalin’s first allies against Trotsky", "Zinoviev and Kamenev", ["Bukharin and Rykov", "Kirov and Zhdanov", "Molotov and Kaganovich"], accept=["zinoviev and kamenev", "kamenev and zinoviev"])
Y("R28", "United Opposition defeated", 1927)
N("R28", "Leader of the Right defeated by 1929", "Nikolai Bukharin", ["Leon Trotsky", "Grigory Zinoviev", "Sergei Kirov"], accept=["bukharin"])
Y("R28", "The Right defeated", 1929)
Y("R29", "Shakhty trial", 1928)
N("R29", "Shakhty defendants", "Engineers and technical specialists", ["Old Bolsheviks", "Army officers", "Kulaks"], accept=["engineers", "specialists", "technical specialists", "engineers and technical specialists"])
Y("R30", "First Five-Year Plan begins", 1928)
Y("R30", "Mass collectivisation drive accelerates", 1929)
Y("R31", "Kirov assassinated", 1934)
N("R31", "Leningrad leader murdered in 1934", "Sergei Kirov", ["Andrei Zhdanov", "Sergo Ordzhonikidze", "Grigory Zinoviev"], accept=["kirov"])
Y("R32", "Zinoviev and Kamenev executed", 1936)
Y("R32", "Bukharin and Rykov executed", 1938)
N("R32", "Former police chief executed in 1938", "Genrikh Yagoda", ["Nikolai Yezhov", "Lavrenti Beria", "Felix Dzerzhinsky"], accept=["yagoda"])
Y("R32", "Trotsky assassinated", 1940)
Y("R33", "NKVD mass operations", 1937)
N("R33", "Three-person bodies sentencing without normal trial", "Troikas", ["Soviets", "Politburos", "Commissariats"], accept=["troikas", "troika"])
Y("R34", "Stalin Constitution", 1936)
X("R34", "Article calling the Party the “leading core”", 126, [6, 1, 58])
E("R35", "GKO", "State Defence Committee",
  ["Supreme military command", "Secret police", "Party Secretariat"])
Y("R35", "GKO formed under Stalin", 1941)
Y("R35", "Chechens and Ingush deported", 1944)
N("R36", "Marshal demoted from the centre in 1946", "Georgy Zhukov", ["Ivan Konev", "Mikhail Tukhachevsky", "Konstantin Rokossovsky"], accept=["zhukov"])
Y("R36", "Leningrad Affair begins", 1949)
X("R37", "Years without a Party Congress before 1952", 13, [5, 8, 18], unit="years")
Y("R37", "Politburo renamed the Presidium", 1952)

# Khrushchev
Y("R38", "Stalin dies", 1953)
N("R38", "Promoted the 1953 amnesty, then executed", "Lavrenti Beria", ["Georgy Malenkov", "Vyacheslav Molotov", "Nikolai Bulganin"], accept=["beria"])
Y("R38", "Beria executed", 1953)
Y("R39", "Khrushchev becomes First Secretary", 1953)
Y("R39", "Malenkov loses the premiership", 1955)
N("R39", "Replaced Malenkov as premier", "Nikolai Bulganin", ["Vyacheslav Molotov", "Lazar Kaganovich", "Nikita Khrushchev"], accept=["bulganin"])
Y("R40", "KGB created", 1954)
E("R40", "Socialist legality", "Legal procedure and limits on arbitrary police action",
  ["Legal opposition parties", "Abolition of the secret police", "Elections to the Politburo"])
Y("R41", "Secret Speech", 1956)
N("R41", "Party Congress of the Secret Speech", "Twentieth", ["Nineteenth", "Twenty-Second", "Seventeenth"], accept=["twentieth", "20th", "20"])
E("R41", "What the Secret Speech protected", "Lenin’s standing and Communist Party rule",
  ["Stalin’s wartime record", "The personality cult", "The 1930s show trials"])

# Education
N("R42", "Education commissariat", "Narkompros", ["Sovnarkom", "Gosplan", "Komsomol"], accept=["narkompros"])
N("R42", "Head of Narkompros", "Anatoly Lunacharsky", ["Nadezhda Krupskaya", "Nikolai Bukharin", "Andrei Zhdanov"], accept=["lunacharsky", "lunacharskii"])
Y("R42", "Church schools placed under state control", 1918)
Y("R43", "Literacy campaign begins", 1919)
X("R43", "Completed literacy courses, 1920–26", 5, [1, 10, 20], unit="million")
E("R44", "Dalton Plan", "Pupils organised their own assignments with teacher guidance",
  ["Strict exams and set textbooks", "Compulsory factory work for pupils", "Teaching only in Russian"])
X("R45", "School enrolment, 1929", 14, [8, 20, 30], unit="million")
Y("R46", "Short Course history of the Party", 1938)
E("R46", "The Short Course", "Official Party history elevating Stalin",
  ["A crash literacy programme", "A teacher-training scheme", "Khrushchev’s critique of Stalin"])
Y("R47", "Fees for upper secondary and higher education", 1940)
Y("R47", "Remaining education fees abolished", 1956)
Y("R48", "Khrushchev’s school reform", 1958)
X("R48", "Compulsory schooling after the 1958 reform", 8, [7, 10, 11], unit="years")
N("R49", "Reversed the most unpopular parts of the 1958 reform", "Leonid Brezhnev", ["Yuri Andropov", "Alexei Kosygin", "Mikhail Gorbachev"], accept=["brezhnev"])

# Later politics overview
Y("R50", "Brezhnev dies", 1982)
N("R50", "Leader, 1982–84", "Yuri Andropov", ["Konstantin Chernenko", "Leonid Brezhnev", "Mikhail Gorbachev"], accept=["andropov"])
N("R50", "Leader, 1984–85", "Konstantin Chernenko", ["Yuri Andropov", "Mikhail Gorbachev", "Andrei Gromyko"], accept=["chernenko"])
Y("R50", "Gorbachev becomes leader", 1985)
Y("R51", "Law on State Enterprises", 1987)
Y("R51", "Law on Cooperatives", 1988)
E("R51", "Perestroika", "Restructuring",
  ["Openness", "Democratisation", "Acceleration"])
E("R52", "Glasnost", "Openness",
  ["Restructuring", "Acceleration", "Democratisation"])
Y("R52", "Congress of People’s Deputies elections", 1989)
Y("R53", "Article 6 removed", 1990)
Y("R53", "Gorbachev becomes USSR President", 1990)
E("R53", "How Gorbachev became President", "Elected by the Congress of People’s Deputies",
  ["Direct popular vote", "Appointed by the Politburo", "Chosen by the republics’ leaders"])
Y("R54", "Yeltsin elected Russian President", 1991)
E("R54", "Yeltsin’s office in 1991", "President of the Russian Republic",
  ["President of the USSR", "General Secretary of the Party", "Chairman of Sovnarkom"])
Y("R55", "Hardliners’ coup against Gorbachev", 1991)
Y("R55", "USSR dissolved", 1991)
E("R55", "Order of events, 1991", "Yeltsin elected, then the failed coup, then dissolution",
  ["Failed coup, then Yeltsin elected, then dissolution", "Dissolution, then Yeltsin elected, then coup", "Yeltsin elected, then dissolution, then coup"])
