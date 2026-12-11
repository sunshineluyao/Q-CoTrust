"""Draw desktop and phone SVG covers directly from the archived paired contrasts."""

import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / 'docs/media'
MINT, VIOLET, GOLD = '#6EE1D4', '#CAAAFF', '#FFD58C'
WHITE, MUTED, EDGE = '#F9F6FF', '#D6CEE5', '#61566F'
FONT = 'system-ui, -apple-system, Segoe UI, sans-serif'


def label(x, y, value, size, color=WHITE, weight=500, anchor='start'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{color}">{escape(value)}</text>')


def system_drawing(x, y, scale):
    # One source distributes two shares in advance. No decision-time message is drawn.
    return f'''<g transform="translate({x} {y}) scale({scale})" stroke-linejoin="round" stroke-linecap="round">
      <ellipse cx="154" cy="121" rx="141" ry="25" fill="#121021"/>
      <path d="M155 44 L155 59 L65 108 M155 59 L244 108" fill="none" stroke="#514067" stroke-width="9"/>
      <path d="M155 44 L155 59 L65 108 M155 59 L244 108" fill="none" stroke="{VIOLET}" stroke-width="2.6" stroke-dasharray="5 8"/>
      <g fill="url(#metal)" stroke="#8C7FA3" stroke-width="2"><path d="M122 28 L154 9 L188 28 L156 49 Z"/>
      <path d="M122 28 L156 49 L156 60 L122 39 Z" fill="#4A335F"/><path d="M156 49 L188 28 L188 39 L156 60 Z" fill="#281E39"/></g>
      <ellipse cx="149" cy="27" rx="8" ry="4.7" fill="none" stroke="{VIOLET}" stroke-width="2"/>
      <ellipse cx="159" cy="30" rx="8" ry="4.7" fill="none" stroke="{MINT}" stroke-width="2"/>
      {station(48,108)}{station(258,108)}
    </g>'''


def station(x, y):
    return f'''<g transform="translate({x} {y})" stroke-width="1.7">
      <path d="M-34 7 L0 -10 L34 7 L0 24 Z" fill="#483358" stroke="#9C87B3"/>
      <path d="M-34 7 L0 24 L0 32 L-34 15 Z" fill="#30253F" stroke="#756887"/>
      <path d="M0 24 L34 7 L34 15 L0 32 Z" fill="#211E36" stroke="#756887"/>
      <path d="M-18 4 L-18 -14 L13 -29 L13 -11 Z" fill="#202A3A" stroke="{MINT}"/>
      <path d="M-13 -6 L-8 -9 L-5 -6 L0 -16 L4 -13 L9 -17" fill="none" stroke="{MINT}"/>
    </g>'''


def contrast_plot(x, y, width, row_step, size, contrasts):
    # The line endpoints are the archived paired 95% intervals. The horizontal axis is shared.
    def px(value):
        return round(x + (value + .02) / .12 * width, 2)
    art = []
    first, last = y + 22, y + row_step + 24
    for tick in (-.02, 0, .04, .08, .10):
        tick_x = px(tick)
        art.append(f'<path d="M{tick_x} {first-7} v27 M{tick_x} {last-9} v27" stroke="{MUTED if tick == 0 else EDGE}" stroke-width="{1.8 if tick == 0 else 0.8}" opacity="{0.95 if tick == 0 else 0.55}"/>')
    for i, (key, title, tint) in enumerate([('111--000','Classical without safeguards',GOLD),('111--001','Classical with equal safeguards',MINT)]):
        row = contrasts[key]
        at = y + i * row_step
        low, center, high = (px(float(row[k])) for k in ('ci95_low','mean','ci95_high'))
        value = f"{float(row['mean']):+.3f}".replace('-', '−')
        art.extend([label(x, at, title, size),label(x + width, at, value, size+2,tint,700,'end'),
                    f'<path d="M{low} {at+27} H{high} M{low} {at+22} v10 M{high} {at+22} v10" fill="none" stroke="{tint}" stroke-width="3"/>'])
        if i:
            art.append(f'<path d="M{center} {at+21} l6 6 -6 6 -6 -6z" fill="{tint}"/>')
        else:
            art.append(f'<circle cx="{center}" cy="{at+27}" r="5" fill="{tint}"/>')
    axis_y = last + 32
    for tick, title in [(-.02,'−.02'),(0,'0'),(.04,'+.04'),(.08,'+.08')]:
        art.append(label(px(tick),axis_y,title,size-1,MUTED,450,'middle' if tick!=-.02 else 'start'))
    return ''.join(art)


def cover(phone, rows):
    w, h = (400,662) if phone else (1000,496)
    content = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
               '<title id="title">Q-CoTrust — When is a quantum pair worth using?</title>',
               '<desc id="desc">Two simulated sites share a pair. With equal safeguards the estimated gain is −0.003 net value per task. The paired 95% interval includes zero.</desc>',
               '<defs><linearGradient id="night" x2="1" y2=".8" gradientUnits="objectBoundingBox"><stop stop-color="#141326"/><stop offset=".63" stop-color="#221931"/><stop offset="1" stop-color="#162833"/></linearGradient><linearGradient id="metal" x2="0" y2="1"><stop stop-color="#765794"/><stop offset="1" stop-color="#3C2D50"/></linearGradient></defs>',
               f'<rect width="{w}" height="{h}" rx="17" fill="url(#night)"/><g font-family="{FONT}">']
    if phone:
        content.extend([label(23,39,'Q-CoTrust',21,VIOLET,700),label(23,86,'When is a quantum',34,WHITE,700),
                        label(23,126,'pair worth using?',34,WHITE,700),label(23,161,'Two sites. One decision deadline.',18,MUTED),
                        label(200,204,'Pre-shared pair',17,VIOLET,600,'middle'),system_drawing(58,207,.92),
                        label(102,357,'Site A',17,MUTED,550,'middle'),label(295,357,'Site B',17,MUTED,550,'middle'),
                        '<path d="M23 378 H377" stroke="#665675"/>',label(23,414,'Gain in net value per task',23,WHITE,650),
                        contrast_plot(24,458,350,68,16,rows),label(23,615,'30 paired simulation runs',18,VIOLET,600),
                        label(23,641,'Bars show 95% intervals.',17,MUTED)])
    else:
        content.extend([label(42,53,'Q-CoTrust',26,VIOLET,700),label(42,117,'When is a quantum pair worth using?',46,WHITE,700),
                        label(44,160,'Two sites must reach a joint decision before a deadline.',24,MUTED),
                        '<path d="M44 189 H958" stroke="#5A4B69"/>',label(220,227,'Pre-shared pair',21,VIOLET,600,'middle'),
                        system_drawing(48,237,1.12),label(102,418,'Site A',21,MUTED,550,'middle'),label(338,418,'Site B',21,MUTED,550,'middle'),
                        '<path d="M436 214 V418" stroke="#534557"/>',label(471,239,'Gain in net value per task',27,WHITE,650),
                        contrast_plot(473,292,470,72,20,rows),label(44,466,'30 paired simulation runs',22,VIOLET,650),
                        label(475,466,'Bars show 95% intervals.',22,MUTED)])
    content.append('</g></svg>');return '\n'.join(content)+'\n'


def main():
    with (ROOT / 'results/camera_ready_sensitivity/matched_role_contrasts.csv').open(encoding='utf-8',newline='') as f:
        rows = {r['contrast']:r for r in csv.DictReader(f) if r['adapter']=='all'}
    MEDIA.mkdir(parents=True,exist_ok=True)
    for phone, suffix in [(False,''),(True,'-mobile')]:
        (MEDIA/f'q-cotrust-hero{suffix}.svg').write_text(cover(phone,rows),encoding='utf-8')


if __name__ == '__main__':
    main()
