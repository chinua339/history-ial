# Core facts for the History IAL recall quiz — added 4 December 2026 (Claude).
#
# These sit ALONGSIDE Chinua's own evidence banks; they do not edit or replace them.
# Selection rule: facts that recur in the indicative content of the official mark schemes
# (WHI01/1D Britain, WHI02/1C Russia, WHI03/1D USA, WHI04/1C Superpowers, 2016–25) and that can be
# reused across several essay questions. Where a mark scheme gets a fact wrong, the card says so under "Careful".
#
# C(id, unit, topic, date, title, evidence, use, limit) adds a card.
# Question helpers are the same as questions_src.py: Y year, M month+year, N name, X number, E meaning.

CARDS = {}
Q = []

def C(cid, unit, topic, date, title, evidence, use, limit):
    assert cid not in CARDS, cid
    CARDS[cid] = dict(unit=unit, topic=topic, date=date, title=title, evidence=evidence, use=use, limit=limit, core=True)

def _add(kind, card, cue, a, wrong=None, **kw):
    Q.append(dict(kind=kind, card=card, q=cue, a=a, wrong=wrong or [], **kw))
def Y(card, cue, year, **kw): _add("year", card, cue, year, **kw)
def M(card, cue, a, wrong, **kw): _add("month", card, cue, a, wrong, **kw)
def N(card, cue, a, wrong, accept=None, **kw): _add("name", card, cue, a, wrong, accept=accept or [], **kw)
def X(card, cue, a, wrong, unit="", **kw): _add("number", card, cue, a, wrong, unit=unit, **kw)
def E(card, cue, a, wrong, **kw): _add("meaning", card, cue, a, wrong, **kw)

B, R, U, S = "Britain", "Russia", "USA", "Superpowers"

# =====================================================================
# BRITAIN 1964–90 — gaps in the personal bank: Northern Ireland, 1978–79,
# Thatcher 1979–90, and the Section C society themes.
# =====================================================================
t = "Northern Ireland 1968–79"
C("BK01", B, t, "1967–69", "Civil rights marches, then troops",
  "NICRA (founded 1967) marched against discrimination in housing, jobs and voting from 1968. After the Battle of the Bogside in Derry in August 1969, British troops were deployed; many Catholics first saw them as protection.",
  "Show the crisis began over civil rights before the IRA campaign and before Direct Rule.",
  "Some mark schemes say Direct Rule “put troops on the streets”. Troops arrived in 1969; Direct Rule came in 1972.")
Y("BK01", "British troops deployed to Northern Ireland", 1969)
N("BK01", "Civil rights group founded in 1967 (initials)", "NICRA", ["SDLP", "UDA", "RUC"], accept=["nicra", "northern ireland civil rights association"])
C("BK02", B, t, "9 August 1971", "Internment without trial",
  "Brian Faulkner’s Stormont government, with Heath’s agreement, interned suspects without trial. 342 were arrested in the first raids, almost all from the nationalist community; no loyalists were held at first.",
  "Explain why nationalists were alienated and IRA recruitment rose.",
  "It was a Stormont decision backed by London, not a Westminster policy alone.")
Y("BK02", "Internment introduced", 1971)
N("BK02", "Northern Ireland Prime Minister who introduced internment", "Brian Faulkner", ["Terence O’Neill", "James Chichester-Clark", "Ian Paisley"], accept=["faulkner"])
X("BK02", "People arrested in the first internment raids", 342, [42, 1200, 3400])
C("BK03", B, t, "30 January 1972", "Bloody Sunday",
  "Paratroopers shot dead 13 civil rights marchers in Derry; a fourteenth died later. The Widgery Report largely cleared the soldiers, which deepened nationalist anger.",
  "Use as the turning point that discredited the army and boosted the Provisional IRA.",
  "The Saville Inquiry (2010) found the killings unjustified; that is outside the 1964–90 period, so use it only as hindsight.")
Y("BK03", "Bloody Sunday", 1972)
X("BK03", "Marchers shot dead on Bloody Sunday itself", 13, [4, 27, 41])
C("BK04", B, t, "March 1972", "Stormont suspended: Direct Rule",
  "Heath suspended the Stormont Parliament and ruled Northern Ireland from London through a new Secretary of State, William Whitelaw. 1972 was the most violent year of the Troubles.",
  "Judge whether Westminster’s direct responsibility made a solution easier or harder.",
  "Direct Rule was meant to be temporary; it lasted, apart from early 1974, beyond 1979.")
Y("BK04", "Stormont suspended; Direct Rule begins", 1972)
N("BK04", "First Secretary of State for Northern Ireland", "William Whitelaw", ["Merlyn Rees", "Roy Mason", "Francis Pym"], accept=["whitelaw"])
C("BK05", B, t, "December 1973–May 1974", "Sunningdale and the Ulster Workers’ Council strike",
  "The Sunningdale Agreement created a power-sharing executive (Faulkner’s Unionists with the SDLP) and a Council of Ireland. It took office in January 1974 but collapsed after a two-week loyalist Ulster Workers’ Council strike in May 1974.",
  "Show that a political settlement existed but could not survive loyalist opposition.",
  "Wilson’s government did not use the army to break the strike; that choice is part of the explanation.")
Y("BK05", "Sunningdale Agreement", 1973)
Y("BK05", "Ulster Workers’ Council strike brings down power-sharing", 1974)
E("BK05", "Power-sharing", "Unionists and nationalists governing together in one executive",
  ["Rule from London through a Secretary of State", "Joint rule of Northern Ireland by Britain and Ireland", "Separate councils for Catholic and Protestant areas"])
C("BK06", B, t, "1969–79", "Paramilitaries on both sides",
  "The Provisional IRA split from the Official IRA in 1969–70 and took its campaign to the mainland; the Birmingham pub bombings (November 1974) killed 21 and led to the Prevention of Terrorism Act. Loyalist groups such as the Ulster Defence Association (1971) and the Ulster Volunteer Force killed Catholics in reprisal.",
  "Weigh paramilitary violence against government decisions (internment, Direct Rule) as the obstacle to a solution.",
  "The January 2025 mark scheme names an “Ulster Defence Force (UDF)”; the group is the Ulster Volunteer Force (UVF).")
Y("BK06", "Birmingham pub bombings", 1974)
N("BK06", "Act rushed through after the Birmingham bombings", "Prevention of Terrorism Act", ["Emergency Powers Act", "Special Powers Act", "Public Order Act"], accept=["prevention of terrorism act", "pta"])
N("BK06", "Largest loyalist paramilitary group, founded 1971", "Ulster Defence Association", ["Ulster Volunteer Force", "Royal Ulster Constabulary", "Ulster Unionist Party"], accept=["uda", "ulster defence association"])

t = "Labour’s fall 1977–79"
C("BK07", B, t, "March 1977–August 1978", "The Lib-Lab Pact",
  "After by-election losses removed Labour’s majority, Callaghan agreed a pact with David Steel’s Liberals: Liberal votes in return for consultation and devolution legislation. Devolution referendums in March 1979 failed (Scotland missed the 40% threshold; Wales voted no).",
  "Explain how Labour survived 1977–78 and why the end of the pact left it exposed.",
  "The Liberals gained little in policy; it was a parliamentary arrangement, not a coalition.")
Y("BK07", "Lib-Lab Pact begins", 1977)
N("BK07", "Liberal leader in the Lib-Lab Pact", "David Steel", ["Jeremy Thorpe", "Jo Grimond", "David Owen"], accept=["steel"])
C("BK08", B, t, "Winter 1978–79", "The Winter of Discontent",
  "Callaghan delayed the expected autumn 1978 election and set a 5% pay limit. Ford workers won 17%; lorry drivers and public-sector workers (NUPE) followed, leaving rubbish uncollected in Leicester Square and the dead unburied in Liverpool.",
  "Use to show the Social Contract had broken down and Labour’s union link had become a liability.",
  "Inflation and unemployment had been falling in 1977–78; the damage was sudden, which is why the timing of the election matters.")
X("BK08", "Callaghan’s pay limit for 1978–79", 5, [10, 3, 8], unit="%")
X("BK08", "Pay rise won by Ford workers, 1978", 17, [5, 10, 25], unit="%")
C("BK09", B, t, "28 March–3 May 1979", "No-confidence vote and the 1979 election",
  "Callaghan’s government lost a vote of no confidence by 311 to 310. In the May election the Conservatives won a majority of 43, helped by Saatchi and Saatchi’s “Labour isn’t working” poster and a swing among skilled workers.",
  "Balance the Winter of Discontent against Thatcher’s appeal, Liberal and SNP decline and Labour divisions.",
  "“Labour isn’t working” appeared in 1978, before the Winter of Discontent.")
X("BK09", "Margin by which Callaghan lost the no-confidence vote", 1, [3, 7, 12], unit="vote")
X("BK09", "Conservative majority, 1979", 43, [21, 102, 144], unit="seats")
N("BK09", "Agency behind “Labour isn’t working”", "Saatchi and Saatchi", ["Ogilvy and Mather", "J. Walter Thompson", "Bartle Bogle Hegarty"], accept=["saatchi", "saatchi and saatchi", "saatchi & saatchi"])

t = "Thatcher at home 1979–90"
C("BK10", B, t, "1979–82", "Monetarism, unemployment and riots",
  "Geoffrey Howe’s budgets cut direct tax, raised VAT and squeezed the money supply. Unemployment passed 3 million in 1982 and manufacturing shrank. Riots broke out in Bristol (1980), Brixton and Toxteth (1981); the Scarman Report pointed to deprivation and policing.",
  "Evidence for social division and the “have and have nots” argument.",
  "Growth returned from 1982 and inflation fell to about 5% by 1983; the record looks different by 1987.")
X("BK10", "Unemployment passed this figure in 1982", 3, [1, 2, 5], unit="million")
Y("BK10", "Brixton and Toxteth riots", 1981)
N("BK10", "Judge who reported on the Brixton riots", "Lord Scarman", ["Lord Widgery", "Lord Denning", "Lord Hailsham"], accept=["scarman", "lord scarman"])
N("BK10", "Chancellor, 1979–83", "Geoffrey Howe", ["Nigel Lawson", "John Major", "Norman Tebbit"], accept=["howe"])
C("BK11", B, t, "1980–90", "Popular capitalism: privatisation and Right to Buy",
  "British Telecom (1984) and British Gas (1986) led a programme that sold most state industry. Shareholders rose from about 3 million (1979) to about 11 million (1990). The Housing Act 1980 gave council tenants the Right to Buy; over a million homes were sold during the 1980s.",
  "The strongest case for “improved opportunities for individuals” and for electoral appeal.",
  "Many new shareholders held shares in only one or two companies, and council housing was not replaced.")
Y("BK11", "British Telecom privatised", 1984)
Y("BK11", "Right to Buy introduced", 1980)
X("BK11", "Individual shareholders by 1990 (approx.)", 11, [3, 6, 20], unit="million")
E("BK11", "Popular capitalism", "Spreading ownership of shares and homes to ordinary people",
  ["Nationalising key industries for the public", "Workers’ control of their own firms", "Raising taxes to fund popular services"])
C("BK12", B, t, "1979–90", "Rolling back the state and tax cuts",
  "Public spending fell from about 44% of GDP (1979) to under 40% (1990). Nigel Lawson’s 1988 Budget cut the basic rate of income tax to 25% and the top rate to 40% (it had been 83% in 1979).",
  "Use for the claim that Thatcher achieved her core economic aim.",
  "Total tax as a share of GDP did not fall much: VAT and National Insurance rose while income tax fell.")
X("BK12", "Top income-tax rate after Lawson’s 1988 Budget", 40, [60, 25, 50], unit="%")
X("BK12", "Basic income-tax rate after the 1988 Budget", 25, [30, 33, 20], unit="%")
N("BK12", "Chancellor of the 1988 tax-cutting Budget", "Nigel Lawson", ["Geoffrey Howe", "John Major", "Norman Lamont"], accept=["lawson"])

t = "Unions and the miners 1979–86"
C("BK13", B, t, "1980–84", "Step-by-step union laws",
  "The Employment Acts of 1980 (Prior) and 1982 (Tebbit) restricted secondary picketing, weakened the closed shop and made unions liable for damages. The Trade Union Act 1984 required secret ballots before strikes.",
  "Contrast with Heath’s single Industrial Relations Act, which unions defeated.",
  "Union membership was already falling with unemployment; the laws were not the only cause.")
Y("BK13", "Trade Union Act requiring strike ballots", 1984)
N("BK13", "Employment Secretary behind the 1982 Act", "Norman Tebbit", ["James Prior", "Michael Heseltine", "Kenneth Clarke"], accept=["tebbit"])
C("BK14", B, t, "March 1984–March 1985", "The miners’ strike",
  "The National Coal Board under Ian MacGregor announced pit closures. Arthur Scargill’s NUM struck without a national ballot; Nottinghamshire miners kept working. The Battle of Orgreave (June 1984) became the symbol of mass picketing against mass policing. The strike collapsed after a year; Wapping (1986) followed in print.",
  "The decisive defeat of union power and a cause of community division.",
  "Coal stocks had been built up in advance; preparation, not only the law, explains the outcome.")
Y("BK14", "Miners’ strike begins", 1984)
N("BK14", "NUM president in 1984–85", "Arthur Scargill", ["Joe Gormley", "Mick McGahey", "Jack Jones"], accept=["scargill"])
N("BK14", "Site of the mass picket clash, June 1984", "Orgreave", ["Saltley", "Grunwick", "Wapping"], accept=["orgreave"])
E("BK14", "Why the lack of a national ballot mattered", "It let critics call the strike undemocratic and split the miners",
  ["It made the strike illegal under the 1971 Act", "It stopped the TUC paying strike pay", "It meant the strike lasted only weeks"])

t = "Thatcher abroad 1979–90"
C("BK15", B, t, "April–June 1982", "The Falklands War",
  "Argentina invaded on 2 April 1982. A task force retook the islands; the Argentine cruiser General Belgrano was sunk on 2 May and Argentina surrendered on 14 June. 255 British servicemen died.",
  "Use for prestige abroad and the 1983 election, while testing it against economic recovery and Labour’s divisions.",
  "Defence cuts (the withdrawal of HMS Endurance) had encouraged the invasion in the first place.")
Y("BK15", "Falklands War", 1982)
X("BK15", "British servicemen killed in the Falklands", 255, [55, 650, 1200])
N("BK15", "Argentine cruiser sunk, 2 May 1982", "General Belgrano", ["Santa Fe", "Veinticinco de Mayo", "Hercules"], accept=["belgrano", "general belgrano"])
C("BK16", B, t, "1984–90", "Europe: rebate, single market, Bruges",
  "At Fontainebleau (1984) Thatcher won a rebate of 66% of Britain’s net contribution. She backed the Single European Act (1986) to create a single market, and agreed the Channel Tunnel with Mitterrand (1986). The Bruges speech (1988) attacked a European “super-state”; Britain joined the ERM in October 1990.",
  "Show success and growing division: Europe split her Cabinet and triggered Howe’s resignation.",
  "The single market also brought more majority voting, which she later resented.")
Y("BK16", "Fontainebleau rebate", 1984)
Y("BK16", "Single European Act", 1986)
Y("BK16", "Bruges speech", 1988)
C("BK17", B, t, "1979–89", "Rhodesia, Reagan and Gorbachev",
  "The Lancaster House Agreement (December 1979) led to an independent Zimbabwe in 1980. Thatcher allowed US Cruise missiles at Greenham Common (from 1983) and the 1986 raid on Libya from British bases, but objected to the US invasion of Grenada (1983). In 1984 she said of Gorbachev, “We can do business together.”",
  "Evidence of influence beyond Britain’s size, especially as a go-between for Reagan and Gorbachev.",
  "She could not stop Grenada, and the end of the Cold War was driven by Moscow and Washington.")
Y("BK17", "Lancaster House Agreement on Rhodesia", 1979)
N("BK17", "Base of the women’s peace camp against Cruise missiles", "Greenham Common", ["Molesworth", "Holy Loch", "Faslane"], accept=["greenham", "greenham common"])
N("BK17", "Commonwealth island invaded by the USA in 1983", "Grenada", ["Jamaica", "Belize", "Barbados"], accept=["grenada"])
Y("BK17", "“We can do business together”", 1984)

t = "Elections and fall 1981–90"
C("BK18", B, t, "1981–87", "A divided opposition",
  "The “Gang of Four” (Jenkins, Owen, Williams, Rodgers) founded the SDP in March 1981. In 1983 Labour under Michael Foot won 27.6% to the Alliance’s 25.4%, and the Conservatives took a majority of 144 on 42%. In 1987 the majority was 102.",
  "The vote split explains the size of the majorities better than a surge for the Conservatives.",
  "The Conservative vote share fell slightly between 1979 and 1983.")
Y("BK18", "SDP founded", 1981)
X("BK18", "Conservative majority, 1983", 144, [43, 102, 21], unit="seats")
X("BK18", "Conservative majority, 1987", 102, [43, 144, 21], unit="seats")
N("BK18", "Labour leader at the 1983 election", "Michael Foot", ["Neil Kinnock", "James Callaghan", "Tony Benn"], accept=["foot"])
C("BK19", B, t, "1989–November 1990", "Poll Tax and the fall of Thatcher",
  "The Community Charge replaced rates in Scotland (1989) and England and Wales (April 1990); a riot in Trafalgar Square followed on 31 March 1990. Lawson resigned in 1989; Howe’s resignation speech (13 November 1990) prompted Michael Heseltine’s challenge. Thatcher won 204 to 152, four votes short of outright victory, and withdrew; John Major succeeded her.",
  "Weigh the Poll Tax against Europe and the loss of ministerial support.",
  "Westland (1986), when Heseltine resigned, shows the strains began long before 1990.")
N("BK19", "Official name of the Poll Tax", "Community Charge", ["Council Tax", "Domestic Rates", "Local Income Tax"], accept=["community charge"])
Y("BK19", "Poll Tax riot in Trafalgar Square", 1990)
N("BK19", "Challenged Thatcher for the leadership in 1990", "Michael Heseltine", ["Geoffrey Howe", "John Major", "Douglas Hurd"], accept=["heseltine"])
X("BK19", "Votes Thatcher was short of a first-ballot win", 4, [2, 16, 30], unit="votes")
Y("BK19", "Westland affair", 1986)

t = "Society: women, education, crime, culture"
C("BK20", B, t, "1970–76", "Laws for women",
  "The Equal Pay Act (1970) came fully into force in December 1975. The Sex Discrimination Act (1975) set up the Equal Opportunities Commission. The Matrimonial Property Act (1970) recognised housework in divorce settlements; the Domestic Violence Act (1976) gave injunctions. Germaine Greer’s The Female Eunuch (1970) and the Miss World protest (1970) publicised the movement.",
  "The legal side of the “feminist revolution”, to weigh against attitudes and representation.",
  "Equal pay was hard to enforce; women’s hourly pay stayed around three-quarters of men’s.")
Y("BK20", "Equal Pay Act passed", 1970)
Y("BK20", "Sex Discrimination Act", 1975)
N("BK20", "Body created by the Sex Discrimination Act", "Equal Opportunities Commission", ["Commission for Racial Equality", "ACAS", "Women’s National Commission"], accept=["eoc", "equal opportunities commission"])
N("BK20", "Author of The Female Eunuch", "Germaine Greer", ["Mary Whitehouse", "Shirley Williams", "Barbara Castle"], accept=["greer"])
C("BK21", B, t, "1965–88", "From comprehensives to the national curriculum",
  "Crosland’s Circular 10/65 asked councils to plan comprehensive schools to replace the eleven-plus; Thatcher’s Circular 10/70 withdrew the pressure, yet comprehensives kept growing. The Open University received its charter in 1969. Kenneth Baker’s Education Reform Act (1988) brought a national curriculum; GCSEs were first sat in 1988.",
  "Compare change in structure (comprehensives) with change in content and control (1988).",
  "Some grammar schools survived and selection by house price replaced selection by exam.")
N("BK21", "Circular asking councils for comprehensive plans", "Circular 10/65", ["Circular 10/70", "Circular 7/66", "Circular 4/74"], accept=["10/65", "circular 10/65"])
Y("BK21", "Open University charter", 1969)
N("BK21", "Minister behind the 1988 Education Reform Act", "Kenneth Baker", ["Keith Joseph", "Kenneth Clarke", "Shirley Williams"], accept=["baker"])
Y("BK21", "First GCSE exams", 1988)
C("BK22", B, t, "1964–90", "Rising crime and how it was counted",
  "Recorded crime in England and Wales rose from about 1.1 million (1964) to about 4.5 million (1990). Car theft, credit-card and computer fraud and drug offences grew. The British Crime Survey (from 1982) showed much crime was never reported. PACE (1984) regulated police powers; the Crown Prosecution Service began in 1986.",
  "Separate real rises from changes in reporting and recording.",
  "Recorded figures are not the same as actual crime; say which you mean.")
X("BK22", "Recorded crime in England and Wales, 1990 (approx.)", 4.5, [1.1, 2.5, 9], unit="million")
N("BK22", "1984 Act regulating police powers (initials)", "PACE", ["CPS", "PTA", "BCS"], accept=["pace", "police and criminal evidence act"])
Y("BK22", "First British Crime Survey", 1982)
C("BK23", B, t, "1964–82", "Swinging London, pop and television",
  "Time magazine’s “London: The Swinging City” (April 1966) shows how far the image was media-made. Pirate Radio Caroline (1964) was closed by law in 1967, when the BBC launched Radio 1. Colour TV arrived in 1967 and Channel 4 in 1982; by the 1970s over 90% of households had a television.",
  "Use for national reach (TV, radio) against the London-only “swinging sixties”.",
  "Ownership figures show access, not how people’s attitudes changed.")
Y("BK23", "Time’s “London: The Swinging City”", 1966)
N("BK23", "Pirate radio station launched in 1964", "Radio Caroline", ["Radio Luxembourg", "Radio 1", "Capital Radio"], accept=["caroline", "radio caroline"])
Y("BK23", "BBC Radio 1 launched", 1967)
Y("BK23", "Channel 4 launched", 1982)

# =====================================================================
# RUSSIA 1917–91 — gaps in the personal bank: the economy, Brezhnev,
# religion, dissent, culture, work, women and family.
# =====================================================================
t = "Economy 1917–28"
C("RK01", R, t, "1918–21", "War Communism",
  "From mid-1918 large industry was nationalised and run through Vesenkha, private trade was banned and grain was seized by forced requisitioning (prodrazverstka). By 1921 industrial output had fallen to about a fifth of 1913 and grain to under half; famine killed about five million.",
  "Show how ideology and Civil War emergency combined; compare with collectivisation.",
  "Historians disagree whether it was a planned leap to communism or emergency improvisation; argue it, do not assume it.")
Y("RK01", "Decree nationalising large-scale industry", 1918)
E("RK01", "Prodrazverstka", "Forced requisitioning of grain from peasants",
  ["A tax in kind on peasant surplus", "State farms run by workers", "Rationing of bread in towns"])
X("RK01", "Industrial output in 1921 as a share of 1913 (approx.)", 20, [50, 75, 5], unit="%")
N("RK01", "Province of the great peasant revolt of 1920–21", "Tambov", ["Kronstadt", "Kharkov", "Novocherkassk"], accept=["tambov"])
C("RK02", R, t, "1921–28", "The NEP and its strains",
  "The NEP kept the “commanding heights” (heavy industry, banks, foreign trade) in state hands but let peasants sell surplus and Nepmen trade. Output recovered to about 1913 levels by 1926–27. The 1923 “scissors crisis” and the 1927–28 grain procurement crisis exposed the tension with industrial goals.",
  "Judge success by recovery, and failure by ideology and grain supply.",
  "Recovery from a very low 1921 base made growth look faster than it was.")
E("RK02", "Commanding heights", "Heavy industry, banks and foreign trade kept under state control",
  ["Leading posts in the Party", "Large farms owned by kulaks", "The Politburo’s control of the army"])
E("RK02", "Scissors crisis", "Farm prices fell while factory prices rose",
  ["Wages rose faster than prices", "Grain exports fell while imports rose", "Party and state split over policy"])
Y("RK02", "Scissors crisis", 1923)
Y("RK02", "Stalin’s Urals-Siberian method of grain seizure", 1928)

t = "Stalin’s economy 1928–53"
C("RK03", R, t, "1928–41", "Five-Year Plans and Stakhanovism",
  "Gosplan set targets for heavy industry; the First Plan was declared complete in four years. New industrial centres such as Magnitogorsk were built. Alexei Stakhanov cut 102 tonnes of coal in one shift in 1935, about 14 times his quota, launching a campaign of record-breaking.",
  "Heavy industry grew rapidly; consumer goods, quality and living standards suffered.",
  "Official output figures were inflated; use them as claims, not facts.")
N("RK03", "State planning agency", "Gosplan", ["Vesenkha", "Narkompros", "Sovnarkhoz"], accept=["gosplan"])
N("RK03", "Steel city built in the Urals", "Magnitogorsk", ["Novocherkassk", "Norilsk", "Dneprostroi"], accept=["magnitogorsk"])
Y("RK03", "Stakhanov’s coal record", 1935)
X("RK03", "Coal Stakhanov cut in one shift", 102, [14, 47, 250], unit="tonnes")
C("RK04", R, t, "1929–37", "Collectivisation",
  "From December 1929 Stalin called for the “liquidation of the kulaks as a class”; millions were deported. “Dizzy with Success” (March 1930) briefly paused the drive. About 93% of households were in collective (kolkhoz) or state (sovkhoz) farms by 1937, with machinery held in Machine Tractor Stations. Livestock numbers roughly halved and famine in 1932–33 killed millions, especially in Ukraine.",
  "Show control and grain extraction were achieved; production and lives were the price.",
  "“Kulak” was applied to any peasant who resisted, not only rich ones.")
Y("RK04", "“Dizzy with Success” article", 1930)
X("RK04", "Share of peasant households collectivised by 1937", 93, [50, 70, 100], unit="%")
E("RK04", "Machine Tractor Stations", "State depots holding farm machinery and watching the kolkhozes",
  ["Private workshops of the Nepmen", "Factories making tractors for export", "Training colleges for agronomists"])
Y("RK04", "Famine in Ukraine and Kazakhstan", 1932)

t = "Economy 1953–91"
C("RK05", R, t, "1954–64", "Khrushchev’s farming campaigns",
  "The Virgin Lands scheme (from 1954) ploughed up land in Kazakhstan and western Siberia, and harvests rose at first. Khrushchev raised procurement prices, abolished the MTS (1958) and pushed maize. Soil erosion and the poor 1963 harvest forced grain imports from North America.",
  "Early gains versus later failure: a good test of “success” questions.",
  "Agriculture still employed a large share of workers; productivity stayed far below the USA’s.")
Y("RK05", "Virgin Lands scheme launched", 1954)
Y("RK05", "Machine Tractor Stations abolished", 1958)
Y("RK05", "Harvest failure leads to grain imports", 1963)
C("RK06", R, t, "1957–62", "Khrushchev’s industry and Novocherkassk",
  "In 1957 Khrushchev replaced many central ministries with 105 regional economic councils (sovnarkhozy). The Seven-Year Plan (1959–65) favoured chemicals, housing and consumer goods. Price rises in 1962 provoked a strike at Novocherkassk, where troops killed over twenty protesters.",
  "Shows reform of planning structure and the limits of consumer improvement.",
  "Decentralisation caused regional favouritism and was reversed in 1965.")
N("RK06", "Regional economic councils of 1957", "Sovnarkhozy", ["Gosplan", "Kolkhozy", "Soviets"], accept=["sovnarkhozy", "sovnarkhoz"])
X("RK06", "Number of regional economic councils created in 1957", 105, [15, 50, 300])
Y("RK06", "Novocherkassk shootings", 1962)
C("RK07", R, t, "1964–82", "Kosygin reform, defence spending and stagnation",
  "Kosygin’s 1965 reform gave enterprises profit and sales targets but faded after 1968. Living standards rose (more TVs, fridges, housing) while growth slowed. Defence took a large and rising share of GDP (estimates run from about 12% to over 15%), and the USSR imported grain.",
  "Supports both “stability” and “stagnation” readings of Brezhnev.",
  "Soviet defence spending figures are Western estimates; give a range, not one number.")
Y("RK07", "Kosygin reform", 1965)
N("RK07", "Premier behind the 1965 economic reform", "Alexei Kosygin", ["Nikolai Podgorny", "Mikhail Suslov", "Yuri Andropov"], accept=["kosygin"])
E("RK07", "Era of stagnation", "Gorbachev’s label for slowing growth under Brezhnev",
  ["Stalin’s pause in collectivisation", "The NEP’s low-growth years", "The economic collapse of 1991"])
C("RK08", R, t, "1985–90", "Gorbachev’s economic reforms",
  "Gorbachev began with “acceleration” (uskorenie) and an anti-alcohol campaign (1985) that cost the budget heavily. Chernobyl (April 1986) exposed secrecy and cost billions. Later laws allowed enterprise independence and co-operatives, but the 500 Days plan for a fast market transition was shelved in 1990.",
  "Half-reform: the old system was weakened before a market one existed.",
  "Falling world oil prices from 1986 hit revenue whatever the reforms.")
E("RK08", "Uskorenie", "Acceleration",
  ["Openness", "Restructuring", "Democratisation"])
Y("RK08", "Anti-alcohol campaign", 1985)
Y("RK08", "Chernobyl disaster", 1986)
Y("RK08", "500 Days plan shelved", 1990)

t = "Government 1957–82"
C("RK09", R, t, "1957–64", "Khrushchev’s challenges and fall",
  "In 1957 the “Anti-Party Group” (Molotov, Malenkov, Kaganovich) outvoted Khrushchev in the Presidium, but the Central Committee backed him. At the 22nd Congress (1961) Stalin’s body was removed from the Mausoleum. Khrushchev split the Party into industrial and agricultural wings (1962) and was removed in October 1964.",
  "Shows de-Stalinisation had political limits and that reforms angered the Party elite.",
  "His removal was peaceful and he retired: itself a sign of change since Stalin.")
Y("RK09", "Anti-Party Group defeated", 1957)
Y("RK09", "Stalin’s body removed from the Mausoleum", 1961)
Y("RK09", "Khrushchev removed", 1964)
C("RK10", R, t, "1964–82", "Brezhnev: stability of cadres",
  "Brezhnev (First Secretary 1964, General Secretary from 1966) promised “stability of cadres”: officials kept their posts, the leadership aged and corruption grew. The 1977 Constitution’s Article 6 named the Party the “leading and guiding force” of society.",
  "Explain stability as a deliberate choice that became stagnation.",
  "Stability also meant no purges and rising living standards, which many valued.")
E("RK10", "Stability of cadres", "Officials kept their posts long-term",
  ["Regular purges of the Party", "Election of officials by workers", "Rotation of posts every three years"])
Y("RK10", "Brezhnev Constitution", 1977)
Y("RK10", "Brezhnev becomes General Secretary", 1966)

t = "Religion and dissent"
C("RK11", R, t, "1918–90", "Religion: attack, truce, attack, toleration",
  "A 1918 decree separated Church and state. The League of the Militant Godless (founded 1925) led atheist propaganda. In 1943 Stalin allowed the election of a Patriarch in return for wartime support. Khrushchev’s campaign from 1958 roughly halved the number of open churches. The 1988 millennium of Christianity in Rus and a 1990 freedom of conscience law brought toleration.",
  "A clear change-and-continuity theme across all leaders.",
  "Islam and Judaism were also restricted; do not write only about the Orthodox Church.")
N("RK11", "Atheist mass organisation founded in 1925", "League of the Militant Godless", ["Komsomol", "Zhenotdel", "Proletkult"], accept=["league of the militant godless", "militant godless", "league of the godless"])
Y("RK11", "Stalin allows a Patriarch to be elected", 1943)
Y("RK11", "Khrushchev’s anti-religious campaign begins", 1958)
Y("RK11", "Millennium of Christianity celebrated", 1988)
C("RK12", R, t, "1966–86", "Dissent under Brezhnev and Andropov",
  "The trial of writers Sinyavsky and Daniel (1966) began the crackdown. Dissidents circulated samizdat; the Moscow Helsinki Group (1976) monitored rights. Under KGB chairman Yuri Andropov (1967–82) critics were exiled, imprisoned or sent to psychiatric hospitals: Solzhenitsyn was expelled in 1974 and Sakharov exiled to Gorky in 1980 until Gorbachev freed him in 1986.",
  "Shows repression was targeted and quieter than under Stalin.",
  "Dissidents were few; most people conformed, so suppression “worked” partly because the movement was small.")
Y("RK12", "Sinyavsky–Daniel trial", 1966)
N("RK12", "KGB chairman 1967–82", "Yuri Andropov", ["Lavrenti Beria", "Konstantin Chernenko", "Mikhail Suslov"], accept=["andropov"])
E("RK12", "Samizdat", "Self-published writing copied by hand and passed secretly",
  ["State-approved literature", "Foreign radio broadcasts", "Official Party newspapers"])
Y("RK12", "Solzhenitsyn expelled", 1974)
N("RK12", "City to which Sakharov was exiled", "Gorky", ["Novosibirsk", "Perm", "Sverdlovsk"], accept=["gorky", "gorki", "nizhny novgorod"])

t = "Culture 1917–64"
C("RK13", R, t, "1932–53", "Socialist Realism and Zhdanovism",
  "A 1932 decree dissolved independent groups into a single Union of Soviet Writers; its 1934 congress made Socialist Realism compulsory. In 1946 Zhdanov’s decrees attacked Akhmatova and Zoshchenko, and in 1948 composers such as Shostakovich.",
  "The contrast with the relative variety of the 1920s answers “change” questions on culture.",
  "The 1920s were not free: Glavlit censorship began in 1922.")
Y("RK13", "Union of Soviet Writers created", 1932)
E("RK13", "Socialist Realism", "Art showing life heroically as it should become under socialism",
  ["Experimental abstract art", "Art criticising Soviet reality honestly", "Folk art from the republics"])
Y("RK13", "Zhdanov’s decrees on literature", 1946)
C("RK14", R, t, "1954–64", "The Thaw and its limits",
  "Ehrenburg’s The Thaw (1954) named the era. The 1957 World Youth Festival brought foreign visitors. Pasternak’s Doctor Zhivago was published abroad and he was forced to refuse the 1958 Nobel Prize. Khrushchev approved One Day in the Life of Ivan Denisovich (Novy Mir, 1962), then attacked abstract art at the Manege exhibition weeks later.",
  "Liberalisation was real but controlled from above.",
  "Khrushchev allowed criticism of Stalin, not of the system.")
Y("RK14", "One Day in the Life of Ivan Denisovich published", 1962)
Y("RK14", "Pasternak forced to refuse the Nobel Prize", 1958)
N("RK14", "Journal that published Ivan Denisovich", "Novy Mir", ["Pravda", "Izvestia", "Krokodil"], accept=["novy mir"])
Y("RK14", "World Youth Festival in Moscow", 1957)

t = "Women, family and work"
C("RK15", R, t, "1918–30", "Revolutionary family law",
  "The 1918 Family Code created civil marriage and easy divorce. Abortion was legalised in 1920, the first country to do so. The Zhenotdel (women’s department, 1919–30) was led first by Inessa Armand, then Alexandra Kollontai. Easy “postcard divorce” often left women abandoned.",
  "Legal equality versus practical outcomes for women.",
  "Few women reached political power; the Zhenotdel was closed in 1930.")
Y("RK15", "Abortion legalised", 1920)
Y("RK15", "Zhenotdel closed", 1930)
N("RK15", "First head of the Zhenotdel", "Inessa Armand", ["Alexandra Kollontai", "Nadezhda Krupskaya", "Valentina Tereshkova"], accept=["armand", "inessa armand"])
C("RK16", R, t, "1936–55", "The Great Retreat and the double burden",
  "In 1936 abortion was banned and divorce made harder. The 1944 Family Law honoured mothers of ten or more as “Mother Heroine” and stopped recognising unregistered marriages. Women in the workforce rose from about 3 million (1928) to 13 million (1940), yet still did most housework: the “double burden”. Abortion was legal again from 1955.",
  "Shows both opportunity (work, education) and pressure (family duty).",
  "Women were paid less and were concentrated in lower-status jobs.")
Y("RK16", "Abortion banned", 1936)
N("RK16", "Title for mothers of ten or more children", "Mother Heroine", ["Hero of Socialist Labour", "Order of Lenin", "Stakhanovite"], accept=["mother heroine"])
Y("RK16", "Abortion legal again", 1955)
X("RK16", "Women in the workforce by 1940", 13, [3, 6, 25], unit="million")
E("RK16", "Double burden", "Paid work plus most of the housework and childcare",
  ["Two jobs in different factories", "Military service and factory work", "Higher taxes on unmarried women"])
C("RK17", R, t, "1932–80s", "Controlling and rewarding workers",
  "Internal passports (1932) limited movement; labour books (1938) and the 1940 law made lateness and quitting crimes. Khrushchev repealed the 1940 law in 1956 and launched mass housing: the five-storey khrushchevki. By the 1980s most families had their own flat rather than a shared communal one.",
  "Compare Stalin’s coercion with Khrushchev and Brezhnev’s social contract.",
  "Housing remained short and waiting lists long.")
Y("RK17", "Internal passports introduced", 1932)
Y("RK17", "1940 labour law repealed", 1956)
E("RK17", "Khrushchevki", "Cheap prefabricated five-storey blocks of flats",
  ["Collective farms in the Virgin Lands", "Communal apartments shared by families", "Labour camps for workers"])

# =====================================================================
# USA CIVIL RIGHTS 1865–2009 (WHI03/1D) — new section.
# =====================================================================
t = "Reconstruction 1865–77"
C("UC01", U, t, "1865–70", "The three Reconstruction Amendments",
  "The 13th Amendment (1865) abolished slavery. The 14th (1868) made freed people citizens with “equal protection of the laws”. The 15th (1870) said the vote could not be denied on grounds of race.",
  "The legal foundation every later campaign appealed to, from Plessy to Brown.",
  "The 15th did not stop poll taxes and literacy tests, which avoided mentioning race.")
Y("UC01", "13th Amendment abolishes slavery", 1865)
Y("UC01", "14th Amendment: citizenship and equal protection", 1868)
Y("UC01", "15th Amendment: race no bar to voting", 1870)
C("UC02", U, t, "1865–68", "Andrew Johnson’s Presidential Reconstruction",
  "Johnson let Southern states back with few conditions; they passed Black Codes restricting freed people’s work and movement. He vetoed the Freedmen’s Bureau extension and the Civil Rights Act of 1866, which Congress passed over his veto. He was impeached in 1868 and acquitted by one vote.",
  "Clear evidence for presidents hindering civil rights.",
  "Congress overrode him; his power to block change was limited after 1866.")
E("UC02", "Black Codes", "Southern laws restricting freed people’s work, movement and rights",
  ["Federal laws protecting black voters", "Union army rules for occupied states", "Rules of the Freedmen’s Bureau schools"])
Y("UC02", "Civil Rights Act passed over Johnson’s veto", 1866)
X("UC02", "Margin by which Johnson was acquitted", 1, [3, 10, 19], unit="vote")
C("UC03", U, t, "1865–77", "Radical Reconstruction",
  "The Freedmen’s Bureau (1865) ran schools and labour contracts. The Military Reconstruction Act (1867) divided the South into five military districts and required black male suffrage; about 703,000 black men registered. Hiram Revels became the first black US senator in 1870.",
  "The high point of federal protection before 1954.",
  "Gains depended on federal troops and faded when they left.")
Y("UC03", "Military Reconstruction Act", 1867)
X("UC03", "Military districts in the Reconstruction Act", 5, [3, 7, 11])
N("UC03", "First black US senator", "Hiram Revels", ["Frederick Douglass", "Blanche Bruce", "Robert Smalls"], accept=["revels"])
C("UC04", U, t, "1865–77", "The Klan, white terror and the end of Reconstruction",
  "The Ku Klux Klan was founded in Pulaski, Tennessee in 1865–66. The Ku Klux Klan Act (1871) temporarily broke it, but the White League and massacres such as Colfax (1873) continued. In the Compromise of 1877 Republican Rutherford Hayes became President and federal troops left the South.",
  "Explain why Reconstruction failed: violence plus Northern loss of will.",
  "Violence alone did not end it; the economic depression of 1873 and Northern priorities mattered too.")
N("UC04", "Town where the Ku Klux Klan was founded", "Pulaski", ["Selma", "Colfax", "Memphis"], accept=["pulaski"])
Y("UC04", "Ku Klux Klan Act", 1871)
Y("UC04", "Compromise ends Reconstruction", 1877)
N("UC04", "President after the 1877 Compromise", "Rutherford Hayes", ["Ulysses Grant", "Andrew Johnson", "Grover Cleveland"], accept=["hayes"])

t = "Jim Crow 1883–c1900"
C("UC05", U, t, "1873–98", "The Supreme Court retreats",
  "The Slaughterhouse Cases (1873) narrowed the 14th Amendment. The Civil Rights Cases (1883) struck down the 1875 Civil Rights Act for private businesses. Plessy v Ferguson (1896) upheld “separate but equal”, with Justice Harlan the lone dissenter. Williams v Mississippi (1898) upheld literacy tests.",
  "Central to “Supreme Court as obstacle” questions.",
  "The Court followed Northern indifference as much as it led it.")
Y("UC05", "Civil Rights Cases", 1883)
Y("UC05", "Plessy v Ferguson", 1896)
N("UC05", "Lone dissenter in Plessy", "John Marshall Harlan", ["Oliver Wendell Holmes", "Earl Warren", "Roger Taney"], accept=["harlan"])
N("UC05", "1898 case upholding Mississippi’s voting tests", "Williams v Mississippi", ["Plessy v Ferguson", "Guinn v United States", "Smith v Allwright"], accept=["williams v mississippi", "williams"])
C("UC06", U, t, "1890–1900", "Disfranchisement",
  "Mississippi’s 1890 constitution introduced a poll tax, literacy test and “understanding clause”; other states copied it and added grandfather clauses. In Louisiana registered black voters fell from about 130,000 (1896) to about 5,300 (1900).",
  "The political side of the “economic or political problems” debate.",
  "The laws never mentioned race; that is how they survived the 15th Amendment.")
Y("UC06", "Mississippi constitution introduces voting tests", 1890)
E("UC06", "Grandfather clause", "Voters were exempt from tests if their grandfathers could vote",
  ["Only property owners over 60 could vote", "Voting passed from father to son", "Elderly voters paid no poll tax"])
X("UC06", "Registered black voters in Louisiana, 1900 (approx.)", 5300, [130000, 50000, 900])
C("UC07", U, t, "1881–1909", "Responses: Washington, Wells, Du Bois",
  "Booker T. Washington (Tuskegee, 1881) urged economic self-help in the Atlanta Compromise speech (1895). Ida B. Wells campaigned against lynching, which peaked in the early 1890s. W.E.B. Du Bois rejected accommodation, leading the Niagara Movement (1905) and co-founding the NAACP (1909).",
  "Individual campaigners in 1883–c1900 and the roots of later organisations.",
  "Washington also funded legal challenges in secret; accommodation was a public strategy.")
Y("UC07", "Atlanta Compromise speech", 1895)
N("UC07", "Journalist who led the anti-lynching campaign", "Ida B. Wells", ["Mary McLeod Bethune", "Rosa Parks", "Ella Baker"], accept=["wells", "ida b wells", "ida wells"])
Y("UC07", "NAACP founded", 1909)

t = "Roosevelt 1933–45"
C("UC08", U, t, "1933–45", "The New Deal: help and harm",
  "The AAA (1933) paid landowners to cut production, and many black sharecroppers were evicted. Relief agencies were segregated but reached many: the WPA employed about a million black Americans by 1939. Mary McLeod Bethune led an informal “Black Cabinet” of advisers. About 71% of black voters backed Roosevelt in 1936.",
  "Material help without civil rights laws: the core of Roosevelt questions.",
  "Local Southern officials ran many programmes and often paid black workers less.")
N("UC08", "Leader of the “Black Cabinet”", "Mary McLeod Bethune", ["Eleanor Roosevelt", "Ida B. Wells", "Ella Baker"], accept=["bethune", "mary mcleod bethune"])
E("UC08", "Main harm of the AAA to black farmers", "Landowners evicted sharecroppers when paid to cut output",
  ["It banned black farmers from owning land", "It set lower crop prices for black farmers", "It drafted farm workers into the army"])
X("UC08", "Black vote for Roosevelt in 1936 (approx.)", 71, [30, 50, 95], unit="%")
C("UC09", U, t, "1934–45", "Roosevelt’s limits and the war",
  "Roosevelt would not back anti-lynching bills (Costigan-Wagner, Gavagan) because he needed Southern Democrats. Eleanor Roosevelt helped arrange Marian Anderson’s 1939 Lincoln Memorial concert. A. Philip Randolph’s threatened March on Washington won Executive Order 8802 (1941), banning discrimination in defence industries. The Double V campaign and CORE (1942) followed.",
  "Shows federal action came when campaigners applied pressure.",
  "The FEPC had little power to enforce 8802; the armed forces stayed segregated until 1948.")
X("UC09", "Executive Order banning discrimination in defence industries", 8802, [9981, 10925, 11246])
Y("UC09", "Executive Order 8802", 1941)
N("UC09", "Threatened the 1941 March on Washington", "A. Philip Randolph", ["Martin Luther King", "W.E.B. Du Bois", "Bayard Rustin"], accept=["randolph", "a philip randolph", "philip randolph"])
E("UC09", "Double V campaign", "Victory over fascism abroad and racism at home",
  ["Two votes for every black veteran", "Victory in Europe and the Pacific", "Voting rights and victory bonds"])
Y("UC09", "Marian Anderson at the Lincoln Memorial", 1939)

t = "Pressure for change 1954–65"
C("UC10", U, t, "1954–57", "Brown and massive resistance",
  "Brown v Board of Education (May 1954), argued by Thurgood Marshall for the NAACP, ruled school segregation unconstitutional. Brown II (1955) required only “all deliberate speed”. 101 Southern members of Congress signed the Southern Manifesto (1956). At Little Rock (1957) Eisenhower sent the 101st Airborne to protect nine black students.",
  "Legal breakthrough versus slow enforcement.",
  "By 1964 only about 1–2% of black children in the former Confederate states attended desegregated schools.")
Y("UC10", "Brown v Board of Education", 1954)
N("UC10", "NAACP lawyer who argued Brown", "Thurgood Marshall", ["Earl Warren", "Medgar Evers", "Charles Houston"], accept=["marshall", "thurgood marshall"])
Y("UC10", "Little Rock Central High crisis", 1957)
X("UC10", "Signatories of the Southern Manifesto", 101, [19, 50, 435])
C("UC11", U, t, "1955–57", "The Montgomery Bus Boycott",
  "After Rosa Parks’ arrest on 1 December 1955, the Montgomery Improvement Association, led by Martin Luther King, organised a boycott that lasted 381 days. It ended when Browder v Gayle (1956) ruled bus segregation unconstitutional. The SCLC was founded in 1957.",
  "Mass non-violent action and King’s emergence.",
  "The court case, not the boycott alone, ended segregation on the buses.")
X("UC11", "Length of the Montgomery Bus Boycott", 381, [100, 200, 500], unit="days")
N("UC11", "Court case that ended Montgomery bus segregation", "Browder v Gayle", ["Brown v Board", "Morgan v Virginia", "Boynton v Virginia"], accept=["browder v gayle", "browder"])
Y("UC11", "SCLC founded", 1957)
C("UC12", U, t, "1960–63", "Sit-ins, Freedom Rides, Birmingham",
  "The Greensboro sit-in (February 1960) spread across the South and led to SNCC (April 1960). CORE’s Freedom Rides (1961) tested desegregated bus terminals. In Birmingham (1963) police chief Bull Connor’s dogs and hoses against children won national sympathy; King wrote his “Letter from Birmingham Jail”. About 250,000 joined the March on Washington in August 1963.",
  "Use for the role of SNCC and CORE alongside King.",
  "Albany (1961–62) failed because police avoided violence; media images mattered.")
Y("UC12", "Greensboro sit-in", 1960)
Y("UC12", "Freedom Rides", 1961)
N("UC12", "Birmingham police commissioner, 1963", "Bull Connor", ["George Wallace", "Jim Clark", "Laurie Pritchett"], accept=["connor", "bull connor", "eugene connor"])
X("UC12", "Marchers at the March on Washington (approx.)", 250000, [50000, 1000000, 100000])
C("UC13", U, t, "1964–65", "Freedom Summer and Selma",
  "Freedom Summer (1964) brought volunteers to register voters in Mississippi; three workers were murdered. In Selma, state troopers attacked marchers on “Bloody Sunday” (7 March 1965). In Mississippi black voter registration was about 7% in 1964 and about 60% by 1967.",
  "Links protest to the Voting Rights Act.",
  "Registration rose mainly after federal examiners arrived, not from protest alone.")
Y("UC13", "Selma’s “Bloody Sunday”", 1965)
X("UC13", "Black voter registration in Mississippi, 1964 (approx.)", 7, [25, 40, 60], unit="%")
Y("UC13", "Mississippi Freedom Summer", 1964)

t = "Laws and a divided movement 1964–68"
C("UC14", U, t, "1964–68", "The landmark laws",
  "The Civil Rights Act (July 1964) outlawed segregation in public places and job discrimination (Title VII, enforced by the EEOC). The Voting Rights Act (August 1965) suspended literacy tests and sent federal examiners. The Fair Housing Act (April 1968) followed King’s assassination.",
  "Lyndon Johnson’s strongest evidence as an effective President.",
  "Laws did not change de facto segregation and poverty in Northern cities.")
Y("UC14", "Civil Rights Act", 1964)
Y("UC14", "Voting Rights Act", 1965)
Y("UC14", "Fair Housing Act", 1968)
N("UC14", "Body enforcing Title VII (initials)", "EEOC", ["FEPC", "NAACP", "HUD"], accept=["eeoc", "equal employment opportunity commission"])
C("UC15", U, t, "1965–68", "Black Power and the cities",
  "Malcolm X left the Nation of Islam in 1964 and was killed in February 1965. Riots in Watts (August 1965, 34 dead) and Detroit (1967, 43 dead) exposed Northern ghetto conditions. Stokely Carmichael popularised “Black Power” in 1966; the Black Panthers formed in Oakland that year. The Kerner Report (1968) warned of “two societies, one black, one white”.",
  "Assess the contribution of militancy: pride and community programmes versus white backlash.",
  "Black Power was not one movement; SNCC, the Panthers and the NOI wanted different things.")
Y("UC15", "Malcolm X assassinated", 1965)
Y("UC15", "Watts riot", 1965)
N("UC15", "Popularised “Black Power” in 1966", "Stokely Carmichael", ["Huey Newton", "Malcolm X", "John Lewis"], accept=["carmichael", "stokely carmichael", "kwame ture"])
N("UC15", "City where the Black Panthers were founded", "Oakland", ["Chicago", "Detroit", "Los Angeles"], accept=["oakland"])
Y("UC15", "Kerner Report", 1968)
Y("UC15", "Martin Luther King assassinated", 1968)

t = "Obama and race c2000–09"
C("UC16", U, t, "2001–09", "Progress and its limits in the 2000s",
  "Colin Powell (2001) and Condoleezza Rice (2005) became the first black Secretaries of State. Hurricane Katrina (2005) showed poorer black areas of New Orleans suffering most and the federal response failing. Black poverty and unemployment stayed roughly double white rates.",
  "Use for “changed little” versus “transformed” in 2000–09.",
  "Individual success at the top does not show average conditions changed.")
N("UC16", "First black Secretary of State", "Colin Powell", ["Condoleezza Rice", "Jesse Jackson", "Eric Holder"], accept=["powell", "colin powell"])
Y("UC16", "Hurricane Katrina", 2005)
C("UC17", U, t, "2008–09", "Obama’s victory",
  "Obama beat Hillary Clinton for the nomination after winning Iowa (January 2008) and out-raising her online. His “A More Perfect Union” speech (March 2008) answered the Jeremiah Wright controversy. On 4 November 2008 he beat John McCain with 365 electoral votes and about 53% of the vote, winning about 95% of black voters.",
  "The symbolic peak of the long story; weigh symbolism against material change.",
  "He also won because of the financial crisis and Bush’s unpopularity, not race alone.")
N("UC17", "Republican defeated by Obama in 2008", "John McCain", ["Mitt Romney", "George W. Bush", "Sarah Palin"], accept=["mccain"])
X("UC17", "Obama’s electoral votes, 2008", 365, [270, 332, 426])
N("UC17", "Pastor at the centre of the 2008 controversy", "Jeremiah Wright", ["Jesse Jackson", "Al Sharpton", "Louis Farrakhan"], accept=["wright", "jeremiah wright"])
Y("UC17", "Obama inaugurated", 2009)

t = "Migration and housing 1883–2009"
C("UC18", U, t, "1910–2009", "Migration, ghettos and housing",
  "About 1.6 million black Southerners moved north in the first Great Migration (1910–40) and about 5 million in the second (1940–70). Federal mortgage “redlining” from the 1930s and whites-only suburbs such as Levittown kept black families in inner cities. Shelley v Kraemer (1948) made racial covenants unenforceable. In the 2000s more black families moved to the suburbs.",
  "Essential for settlement-and-housing Section B questions and for showing racial tension was national, not only Southern.",
  "Northern segregation was mostly de facto, which made it harder to challenge in court.")
E("UC18", "Redlining", "Marking black areas as too risky for mortgages",
  ["Drawing voting districts to split black voters", "Segregating buses by a painted line", "Limiting black migration across state lines"])
N("UC18", "1948 case making racial covenants unenforceable", "Shelley v Kraemer", ["Plessy v Ferguson", "Smith v Allwright", "Brown v Board"], accept=["shelley v kraemer", "shelley"])
X("UC18", "Black Southerners who moved in the second Great Migration, 1940–70 (approx.)", 5, [1, 2, 10], unit="million")

# =====================================================================
# SUPERPOWER RELATIONS 1943–90 (WHI04/1C) — new section.
# =====================================================================
t = "Allies to rivals 1943–45"
C("SK01", S, t, "1943–45", "The wartime conferences",
  "At Tehran (1943) the Allies agreed a second front. At Yalta (February 1945) they agreed to divide Germany into zones, set Poland’s eastern border and signed the Declaration on Liberated Europe promising free elections; Stalin promised to fight Japan. At Potsdam (July–August 1945) Truman and Attlee replaced Roosevelt and Churchill and relations cooled.",
  "Use to show co-operation turning into suspicion over Poland and Germany.",
  "Yalta did not “give” Eastern Europe to Stalin: the Red Army was already there.")
Y("SK01", "Tehran Conference", 1943)
M("SK01", "Yalta Conference", "February 1945", ["July 1945", "November 1943", "April 1945"])
N("SK01", "British leader who replaced Churchill at Potsdam", "Clement Attlee", ["Anthony Eden", "Ernest Bevin", "Harold Macmillan"], accept=["attlee"])
E("SK01", "Declaration on Liberated Europe", "A promise of free elections in liberated countries",
  ["A plan to divide Germany permanently", "A treaty creating NATO", "Agreement to share the atomic bomb"])
C("SK02", S, t, "1944–49", "Spheres, losses and the bomb",
  "In the 1944 “percentages agreement” Churchill and Stalin divided influence in the Balkans. The USSR lost an estimated 20–27 million people in the war. The USA used the atomic bomb in August 1945 without sharing it; the Soviet Union tested its own in August 1949.",
  "Explains Soviet security fears and the start of the arms race.",
  "Casualty figures are estimates; give the range.")
Y("SK02", "Percentages agreement", 1944)
Y("SK02", "First Soviet atomic test", 1949)

t = "Division of Europe 1946–49"
C("SK03", S, t, "1946", "Telegrams and the Iron Curtain",
  "George Kennan’s Long Telegram (February 1946) described a Soviet threat to be contained. Churchill’s “Iron Curtain” speech at Fulton, Missouri (March 1946) publicised it. The Soviet ambassador Novikov’s telegram (September 1946) described US policy as a bid for world domination.",
  "Shows mutual misperception: both sides read the other as expansionist.",
  "Churchill was out of office; Truman did not formally endorse the speech.")
N("SK03", "Author of the Long Telegram", "George Kennan", ["Dean Acheson", "George Marshall", "John Foster Dulles"], accept=["kennan"])
Y("SK03", "“Iron Curtain” speech", 1946)
N("SK03", "Town of the “Iron Curtain” speech", "Fulton", ["Zurich", "Potsdam", "Harvard"], accept=["fulton", "fulton missouri"])
N("SK03", "Soviet ambassador whose 1946 telegram mirrored Kennan’s", "Nikolai Novikov", ["Andrei Gromyko", "Vyacheslav Molotov", "Andrei Zhdanov"], accept=["novikov"])
C("SK04", S, t, "1947", "Truman Doctrine, Marshall Plan, Cominform",
  "The Truman Doctrine (March 1947) asked Congress for $400 million for Greece and Turkey and promised to support “free peoples”. The Marshall Plan (June 1947) provided about $13 billion to Western Europe in 1948–52; the USSR made its satellites refuse it. Stalin answered with the Cominform (September 1947), and Zhdanov described the world as “two camps”.",
  "The clearest turning point to containment; key for Section A interpretations of who was to blame.",
  "One mark scheme gives Marshall Aid as “$17 million”: it was about $13 billion delivered (about $17 billion was first proposed).")
X("SK04", "Aid asked for Greece and Turkey in the Truman Doctrine", 400, [40, 4000, 13000], unit="$ million")
X("SK04", "Marshall Aid delivered, 1948–52 (approx.)", 13, [1.3, 17, 130], unit="$ billion")
Y("SK04", "Truman Doctrine", 1947)
Y("SK04", "Cominform set up", 1947)
N("SK04", "Soviet official behind the “two camps” speech", "Andrei Zhdanov", ["Vyacheslav Molotov", "Lavrenti Beria", "Nikolai Novikov"], accept=["zhdanov"])
C("SK05", S, t, "1948–49", "Prague, Berlin and two Germanys",
  "Communists took power in Czechoslovakia in February 1948. After the Western zones introduced the Deutschmark, Stalin blockaded West Berlin from June 1948 to May 1949; the airlift supplied the city. NATO was founded in April 1949, Comecon in January 1949, and the two German states in 1949.",
  "The division of Europe was complete by 1949.",
  "The blockade was a Soviet defeat in propaganda terms: it speeded the creation of West Germany.")
Y("SK05", "Communist coup in Czechoslovakia", 1948)
Y("SK05", "Berlin Blockade begins", 1948)
Y("SK05", "NATO founded", 1949)
N("SK05", "Currency whose introduction triggered the blockade", "Deutschmark", ["Reichsmark", "Ostmark", "Dollar"], accept=["deutschmark", "deutsche mark", "d-mark"])

t = "The Cold War goes global 1949–53"
C("SK06", S, t, "1949–53", "China, NSC-68 and Korea",
  "Mao proclaimed the People’s Republic in October 1949 and signed a treaty with the USSR in 1950. NSC-68 (April 1950) called for a huge military build-up. North Korea invaded the South in June 1950; UN forces under MacArthur and then Chinese troops fought until the armistice of July 1953.",
  "Shows containment becoming global and militarised.",
  "Stalin approved the invasion but avoided direct combat; China carried the fighting.")
Y("SK06", "People’s Republic of China proclaimed", 1949)
N("SK06", "1950 US document calling for a military build-up", "NSC-68", ["Long Telegram", "NSC 162/2", "Truman Doctrine"], accept=["nsc-68", "nsc 68", "nsc68"])
Y("SK06", "Korean War begins", 1950)
Y("SK06", "Korean armistice", 1953)
Y("SK06", "First US hydrogen bomb", 1952)

t = "Coexistence and the Iron Curtain 1953–64"
C("SK07", S, t, "1953–56", "Thaw and crackdown in Eastern Europe",
  "After Stalin’s death (March 1953), Soviet tanks crushed the East German uprising (June 1953). The Austrian State Treaty and Geneva summit (1955) eased tension, but the Warsaw Pact was formed in May 1955 after West Germany joined NATO. Khrushchev spoke of peaceful coexistence in 1956, yet crushed Imre Nagy’s Hungarian rising in November 1956.",
  "Shows coexistence with the West alongside control of the bloc.",
  "The West gave Hungary words but no help, which shows the limits of “rollback”.")
Y("SK07", "East German uprising", 1953)
Y("SK07", "Warsaw Pact formed", 1955)
N("SK07", "Hungarian leader in 1956", "Imre Nagy", ["János Kádár", "Mátyás Rákosi", "Władysław Gomułka"], accept=["nagy", "imre nagy"])
Y("SK07", "Hungarian Rising crushed", 1956)
C("SK08", S, t, "1953–60", "Eisenhower, Sputnik and the U-2",
  "Eisenhower’s New Look relied on nuclear “massive retaliation” (announced by Dulles in 1954). Sputnik (October 1957) suggested a Soviet missile lead. The Camp David talks (1959) raised hopes, but the U-2 spy plane flown by Gary Powers was shot down in May 1960 and the Paris summit collapsed.",
  "Summits that helped versus incidents that hindered.",
  "The “missile gap” was in the USA’s favour; Kennedy exploited it in 1960.")
N("SK08", "US Secretary of State who announced massive retaliation", "John Foster Dulles", ["Dean Acheson", "Dean Rusk", "Henry Kissinger"], accept=["dulles", "john foster dulles"])
Y("SK08", "Sputnik launched", 1957)
Y("SK08", "Camp David talks", 1959)
N("SK08", "U-2 pilot shot down in 1960", "Gary Powers", ["John Glenn", "Rudolf Anderson", "Alan Shepard"], accept=["powers", "gary powers", "francis gary powers"])
C("SK09", S, t, "1958–63", "Berlin: ultimatum and Wall",
  "In November 1958 Khrushchev demanded the West leave Berlin within six months. After the Vienna summit (June 1961) went badly for Kennedy, East Germany built the Wall on 13 August 1961. US and Soviet tanks faced each other at Checkpoint Charlie in October 1961.",
  "The Wall stopped the refugee flow and, oddly, stabilised Berlin.",
  "Kennedy privately accepted the Wall as better than war.")
Y("SK09", "Khrushchev’s Berlin ultimatum", 1958)
Y("SK09", "Vienna summit", 1961)
Y("SK09", "Berlin Wall built", 1961)

t = "Cuba and the Sino-Soviet split"
C("SK10", S, t, "1961–63", "The Cuban Missile Crisis and after",
  "After the failed Bay of Pigs invasion (April 1961), Soviet missiles were placed in Cuba. In October 1962 Kennedy imposed a naval “quarantine”; after thirteen days Khrushchev withdrew the missiles in return for a no-invasion pledge and the secret removal of US Jupiter missiles from Turkey. A hotline (1963) and the Partial Test Ban Treaty (1963) followed.",
  "The standard turning-point argument: crisis management led to arms control.",
  "The arms race continued; the Test Ban did not cover underground tests.")
Y("SK10", "Bay of Pigs", 1961)
M("SK10", "Cuban Missile Crisis", "October 1962", ["April 1961", "August 1961", "June 1963"])
N("SK10", "Country from which US Jupiter missiles were secretly removed", "Turkey", ["Italy", "West Germany", "Britain"], accept=["turkey"])
Y("SK10", "Partial Test Ban Treaty", 1963)
Y("SK10", "Moscow–Washington hotline", 1963)
C("SK11", S, t, "1956–69", "The Sino-Soviet split",
  "Mao rejected de-Stalinisation and peaceful coexistence. The USSR withdrew its advisers from China in 1960, and the split became public. China tested its own atomic bomb in 1964. Border clashes on Zhenbao (Damansky) Island in 1969 brought the two near war and pushed China towards the USA.",
  "Ideology and national interest together; the split made triangular diplomacy possible.",
  "Questions of blame need both sides: Soviet refusal of nuclear help mattered as much as Mao’s ideology.")
Y("SK11", "Soviet advisers withdrawn from China", 1960)
Y("SK11", "First Chinese atomic test", 1964)
Y("SK11", "Sino-Soviet border clashes", 1969)
N("SK11", "River island fought over in 1969", "Zhenbao", ["Quemoy", "Hainan", "Sakhalin"], accept=["zhenbao", "damansky"])

t = "Proxy wars 1964–79"
C("SK12", S, t, "1964–75", "Vietnam and Prague",
  "After the Gulf of Tonkin incident (August 1964) US troops in Vietnam rose to over half a million by 1968; the Tet Offensive (January 1968) undermined US confidence and Saigon fell in April 1975. In August 1968 Warsaw Pact troops ended the Prague Spring; the Brezhnev Doctrine claimed the right to intervene to protect socialism.",
  "War by proxy alongside the first steps to détente.",
  "Neither superpower fought the other directly; that is the point of “proxy”.")
Y("SK12", "Gulf of Tonkin incident", 1964)
Y("SK12", "Warsaw Pact invades Czechoslovakia", 1968)
E("SK12", "Brezhnev Doctrine", "The USSR could intervene to defend socialism in any bloc state",
  ["Each bloc state could choose its own path", "The USSR would never use nuclear weapons first", "Soviet troops would leave Eastern Europe"])
Y("SK12", "Fall of Saigon", 1975)
Y("SK12", "Nuclear Non-Proliferation Treaty signed", 1968)
C("SK13", S, t, "1973–78", "Middle East and Africa",
  "During the Yom Kippur War (October 1973) the USA raised its nuclear alert when the USSR threatened to intervene. Cuban troops backed by Soviet supplies fought in Angola (1975) and Ethiopia (1977–78), which Americans saw as détente being exploited.",
  "Evidence that rivalry continued in the Third World throughout détente.",
  "Cuba acted partly on its own initiative in Angola.")
Y("SK13", "Yom Kippur War", 1973)
N("SK13", "African country where Cuban troops fought from 1975", "Angola", ["Ethiopia", "Mozambique", "Somalia"], accept=["angola"])

t = "Détente 1969–79"
C("SK14", S, t, "1969–79", "The détente agreements",
  "Willy Brandt’s Ostpolitik eased relations with the East. Nixon visited China in February 1972, then signed SALT I and the ABM Treaty in Moscow in May 1972. The Helsinki Final Act (1975) accepted Europe’s borders, with a “third basket” on human rights. SALT II was signed in June 1979 but never ratified.",
  "The high point of co-operation; motives included cost, Vietnam and fear of China.",
  "SALT I froze launchers, not warheads, so MIRVs kept the race going.")
Y("SK14", "Nixon visits China", 1972)
Y("SK14", "SALT I and ABM Treaty", 1972)
Y("SK14", "Helsinki Final Act", 1975)
E("SK14", "Helsinki’s “third basket”", "Human rights and contacts between people",
  ["Recognition of post-war borders", "Trade and technology", "Nuclear arms limits"])
N("SK14", "West German Chancellor of Ostpolitik", "Willy Brandt", ["Helmut Schmidt", "Konrad Adenauer", "Helmut Kohl"], accept=["brandt"])
Y("SK14", "SALT II signed", 1979)

t = "Renewed confrontation 1979–85"
C("SK15", S, t, "1979–80", "Afghanistan and the end of détente",
  "Soviet troops entered Afghanistan in December 1979. Carter withdrew SALT II from the Senate, imposed a grain embargo, announced the Carter Doctrine and led a boycott of the 1980 Moscow Olympics. NATO had already decided (December 1979) to deploy 572 Cruise and Pershing II missiles unless the SS-20s were withdrawn.",
  "The trigger of the “Second Cold War”, before Reagan.",
  "Tension was rising from 1977 over the SS-20s; Afghanistan was the last straw, not the only cause.")
Y("SK15", "Soviet invasion of Afghanistan", 1979)
X("SK15", "Cruise and Pershing II missiles in NATO’s 1979 decision", 572, [108, 1000, 250])
Y("SK15", "US boycott of the Moscow Olympics", 1980)
C("SK16", S, t, "1980–83", "Reagan, Poland and the war scare",
  "Solidarity, led by Lech Wałęsa, was formed in Gdańsk in 1980; General Jaruzelski declared martial law in December 1981. Reagan called the USSR an “evil empire” and announced SDI (“Star Wars”) in March 1983. The Soviets shot down airliner KAL 007 (September 1983), and NATO’s Able Archer exercise (November 1983) alarmed Moscow as Cruise and Pershing deployment began.",
  "1983 as the most dangerous year since 1962.",
  "Reagan’s rhetoric hid a wish to negotiate; he softened from 1984.")
N("SK16", "Leader of Solidarity", "Lech Wałęsa", ["Wojciech Jaruzelski", "Karol Wojtyła", "Władysław Gomułka"], accept=["walesa", "wałęsa", "lech walesa"])
Y("SK16", "Martial law in Poland", 1981)
Y("SK16", "SDI announced", 1983)
N("SK16", "NATO exercise that alarmed Moscow in November 1983", "Able Archer", ["Reforger", "Desert Shield", "Operation Anadyr"], accept=["able archer", "able archer 83"])

t = "End of the Cold War 1985–90"
C("SK17", S, t, "1985–89", "Gorbachev’s new thinking and arms control",
  "Gorbachev met Reagan at Geneva (1985) and Reykjavik (1986). The INF Treaty (December 1987) abolished a whole class of nuclear missiles. In a UN speech (December 1988) Gorbachev announced a cut of 500,000 troops; the last Soviet troops left Afghanistan in February 1989. The “Sinatra Doctrine” (1989) let Eastern Europe go its own way.",
  "Gorbachev as the most significant individual, tested against Reagan and Soviet economic weakness.",
  "Falling oil prices (1986), Chernobyl and the cost of Afghanistan pushed him as much as ideas did.")
Y("SK17", "Reykjavik summit", 1986)
Y("SK17", "INF Treaty", 1987)
X("SK17", "Troop cut Gorbachev announced at the UN, 1988", 500000, [50000, 100000, 1000000])
E("SK17", "Sinatra Doctrine", "Eastern European states could choose their own way",
  ["The USSR would intervene to protect socialism", "US troops would leave Europe", "Arms cuts would be matched one for one"])
Y("SK17", "Last Soviet troops leave Afghanistan", 1989)
C("SK18", S, t, "1989–90", "1989 and German reunification",
  "Solidarity won Poland’s semi-free elections (June 1989), Hungary opened its border, and the Berlin Wall was opened on 9 November 1989. Bush and Gorbachev met at Malta (December 1989). The Two-plus-Four Treaty let a united Germany join NATO, and reunification came on 3 October 1990.",
  "The breakdown of Soviet control as the immediate end of the Cold War in Europe.",
  "The USSR itself survived until December 1991, after the period of this paper.")
M("SK18", "Berlin Wall opened", "November 1989", ["October 1990", "June 1989", "December 1989"])
Y("SK18", "Malta summit", 1989)
Y("SK18", "German reunification", 1990)
