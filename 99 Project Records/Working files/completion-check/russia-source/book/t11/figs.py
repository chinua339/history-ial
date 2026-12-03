NAVY, TEAL, BLUE, GREEN, ORANGE, PURPLE, RED = '#111111', '#111111', '#d62828', '#3b3b3b', '#b8860b', '#5a5248', '#d62828'

def fig(title, svg, caption=''):
    cap = f'<div class="cap">{caption}</div>' if caption else ''
    return f'<div class="fig"><div class="ttl">{title}</div><div style="text-align:center">{svg}</div>{cap}</div>'

# ---------- Timeline 1917-24 ----------
def _timeline():
    W, H = 660, 330
    x0, x1, ay = 40, 630, 150
    yr = lambda y: x0 + (y - 1917) / (1924.3 - 1917) * (x1 - x0)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:660px" role="img" aria-label="Timeline 1917 to 1924">',
         '<g font-family="DejaVu Sans" font-size="9.4" fill="#111111">']
    s.append(f'<line x1="{x0}" y1="{ay}" x2="{x1}" y2="{ay}" stroke="{NAVY}" stroke-width="1.6"/>')
    for y in range(1917, 1925):
        s.append(f'<line x1="{yr(y):.1f}" y1="{ay-4}" x2="{yr(y):.1f}" y2="{ay+4}" stroke="{NAVY}"/>')
        s.append(f'<text x="{yr(y):.1f}" y="{ay+17}" text-anchor="middle" font-weight="bold" font-size="9.5">{y}</text>')
    bx0, bx1, by = yr(1918.4), yr(1921.2), ay + 26
    s.append(f'<rect x="{bx0:.1f}" y="{by}" width="{bx1-bx0:.1f}" height="15" fill="#f6e6b4" stroke="{ORANGE}" stroke-width=".8" rx="3"/>')
    s.append(f'<text x="{(bx0+bx1)/2:.1f}" y="{by+11}" text-anchor="middle" fill="{ORANGE}" font-weight="bold" font-size="8.8">Civil war 1918–21 · War Communism</text>')
    above = [
        (1917.83, ['Oct 1917 (Nov, new style)', 'Bolsheviks seize power'], 1, NAVY, 'middle'),
        (1918.05, ['Jan 1918 Constituent', 'Assembly dissolved'], 2, NAVY, 'middle'),
        (1917.95, ['Dec 1917', 'Cheka set up'], 3, RED, 'middle'),
        (1919.2, ['1919 Cheka made', 'answerable to Politburo'], 1, RED, 'start'),
        (1921.2, ['Mar 1921 Kronstadt; 10th', 'Congress bans factions'], 2, NAVY, 'middle'),
        (1922.25, ['Apr 1922 Stalin', 'General Secretary'], 3, PURPLE, 'middle'),
    ]
    below = [
        (1918.2, ['Mar 1918 Brest-Litovsk;', 'renamed Communist Party'], 1, NAVY, 'middle'),
        (1920.6, ['1920–21', 'Tambov rising'], 1, ORANGE, 'middle'),
        (1922.15, ['1922 Cheka → GPU', '(OGPU from 1923)'], 2, RED, 'end'),
        (1922.95, ['Dec 1922', 'USSR formed'], 1, NAVY, 'middle'),
        (1923.2, ['Mar 1923 Lenin’s', 'third stroke'], 3, PURPLE, 'end'),
        (1924.05, ['Jan 1924 Lenin dies;', '1924 Constitution'], 2, NAVY, 'end'),
    ]
    for d, lines, lev, c, anc in above:
        x = yr(d); ty = ay - 22 - (lev - 1) * 34
        s.append(f'<line x1="{x:.1f}" y1="{ay}" x2="{x:.1f}" y2="{ty+5}" stroke="{c}" stroke-width=".8" stroke-dasharray="2 2"/>')
        tx = x - 3 if anc == 'end' else (x + 3 if anc == 'start' else x)
        for i, t in enumerate(lines):
            fw = ' font-weight="bold"' if i == 0 else ''
            s.append(f'<text x="{tx:.1f}" y="{ty - (len(lines)-1-i)*11:.1f}" text-anchor="{anc}" fill="{c}"{fw}>{t}</text>')
    for d, lines, lev, c, anc in below:
        x = yr(d); ty = ay + 62 + (lev - 1) * 30
        s.append(f'<line x1="{x:.1f}" y1="{ay}" x2="{x:.1f}" y2="{ty-10}" stroke="{c}" stroke-width=".8" stroke-dasharray="2 2"/>')
        tx = x + 3 if anc == 'end' else x
        if anc == 'end': tx = x + 3
        for i, t in enumerate(lines):
            fw = ' font-weight="bold"' if i == 0 else ''
            s.append(f'<text x="{tx:.1f}" y="{ty + i*11:.1f}" text-anchor="{anc}" fill="{c}"{fw}>{t}</text>')
    for lst in (above, below):
        for d, lines, lev, c, anc in lst:
            s.append(f'<circle cx="{yr(d):.1f}" cy="{ay}" r="3.2" fill="{c}"/>')
    s.append('</g></svg>')
    return ''.join(s)

TL = fig('Establishing control: the key dates, 1917–24', _timeline(),
         'Dates before February 1918 are old-style (Julian); the textbook follows this convention. Red = terror; grey = Lenin and the leadership.')

# ---------- Party and state structures ----------
def _box(x, y, w, h, title, sub, col, fill):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{col}" stroke-width="1.3"/>'
            f'<text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-weight="bold" fill="{col}" font-size="10.5">{title}</text>'
            f'<text x="{x+w/2}" y="{y+30}" text-anchor="middle" font-size="8.6" fill="#111111">{sub}</text>')

def _structure():
    W, H = 640, 300
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:640px" role="img" aria-label="Party and state structures under Lenin">',
         '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#111111"/></marker>'
         '<marker id="ahr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#b0263f"/></marker></defs>',
         '<g font-family="DejaVu Sans">']
    s.append(f'<text x="117" y="16" text-anchor="middle" font-weight="bold" font-size="11" fill="{BLUE}">THE STATE (on paper)</text>')
    s.append(f'<text x="522" y="16" text-anchor="middle" font-weight="bold" font-size="11" fill="{TEAL}">THE PARTY (real power)</text>')
    L, R, w, h = 20, 425, 195, 40
    st = [('Sovnarkom', 'c.20 commissars; met daily in civil war'), ('Central Executive Committee', 'oversaw government'),
          ('All-Russian Congress of Soviets', 'supreme law-making body'), ('Local and city soviets', 'elected by ‘useful’ workers')]
    pa = [('Politburo', '7–9 leaders; met daily under Lenin'), ('Central Committee', '30–40 members; too big by 1919'),
          ('Party Congress', 'yearly; debate curbed after 1921'), ('Local Party branches', 'run by Party secretaries')]
    ys = [30, 98, 166, 234]
    for (t, sub), y in zip(st, ys): s.append(_box(L, y, w, h, t, sub, BLUE, '#f6e1d3'))
    for (t, sub), y in zip(pa, ys): s.append(_box(R, y, w, h, t, sub, TEAL, '#efe3cc'))
    for i in range(3):
        for X in (L + w/2, R + w/2):
            s.append(f'<line x1="{X}" y1="{ys[i+1]-2}" x2="{X}" y2="{ys[i]+h+4}" stroke="#111111" stroke-width="1.1" marker-end="url(#ah)"/>')
            s.append(f'<text x="{X+6}" y="{ys[i]+h+18}" font-size="7.8" fill="#5a5248">elects</text>')
    # control arrows party -> state
    for i, lab in [(0, 'Politburo decides'), (2, 'Party members fill it'), (3, 'local bosses rule')]:
        y = ys[i] + h/2
        s.append(f'<line x1="{R-4}" y1="{y}" x2="{L+w+6}" y2="{y}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 3" marker-end="url(#ahr)"/>')
        s.append(f'<text x="{(R+L+w)/2}" y="{y-5}" text-anchor="middle" font-size="8.2" fill="{RED}" font-weight="bold">{lab}</text>')
    s.append('</g></svg>')
    return ''.join(s)

STRUCT = fig('How Russia was governed under Lenin', _structure(),
             'Redrawn from the textbook’s Figure 1.1. Black arrows: who formally elects whom. Red arrows: where control really ran by the early 1920s.')
