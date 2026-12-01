#!/usr/bin/env python3
"""Flat SVG pictures for Unit 6 Work Words (p.70), viewBox 0 0 160 100."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
INK = "#233044"
SKY = "#BDE3FF"


def svg(body, bg=SKY):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" '
            f'role="img"><rect width="160" height="100" fill="{bg}"/>{body}</svg>')


def ground(c="#8ED081", y=78):
    return f'<rect y="{y}" width="160" height="{100-y}" fill="{c}"/>'


def person(x, y, shirt, skin="#F2C29B", s=1.0):
    r = 7 * s
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{skin}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{x-r-3} {y+22*s} a{r+3} {13*s} 0 0 1 {2*r+6} 0 Z" fill="{shirt}" stroke="{INK}" stroke-width="2"/>')


def unemployed():
    b = ground("#D9B98A")
    b += ('<rect x="34" y="52" width="72" height="8" rx="3" fill="#8A5A33"/>'
          '<rect x="40" y="60" width="7" height="18" fill="#8A5A33"/><rect x="93" y="60" width="7" height="18" fill="#8A5A33"/>'
          '<rect x="112" y="34" width="12" height="30" rx="5" fill="#5B6B80"/>'
          '<rect x="106" y="62" width="24" height="7" rx="3" fill="#5B6B80"/>'
          '<text x="64" y="44" font-size="26" font-weight="bold" fill="#E4572E" text-anchor="middle" font-family="sans-serif">?</text>'
          '<rect x="46" y="40" width="16" height="10" rx="2" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2"/>')
    return svg(b)


def earn():
    b = ground()
    b += ('<path d="M80 30 q16 10 12 24 q-2 14 -12 14 q-10 0 -12 -14 q-4 -14 12 -24Z" fill="#F2C230" stroke="#C9930A" stroke-width="2.5"/>'
          '<rect x="72" y="24" width="16" height="8" rx="3" fill="#C9930A"/>'
          '<text x="80" y="58" font-size="17" font-weight="bold" fill="#8A5A00" text-anchor="middle" font-family="sans-serif">$</text>'
          '<circle cx="48" cy="70" r="9" fill="#FFC53D" stroke="#C9930A" stroke-width="2.5"/>'
          '<circle cx="112" cy="70" r="9" fill="#FFC53D" stroke="#C9930A" stroke-width="2.5"/>'
          '<text x="48" y="75" font-size="11" font-weight="bold" fill="#8A5A00" text-anchor="middle" font-family="sans-serif">$</text>'
          '<text x="112" y="75" font-size="11" font-weight="bold" fill="#8A5A00" text-anchor="middle" font-family="sans-serif">$</text>')
    return svg(b)


def salary():
    b = ground("#B8D8EA")
    b += ('<rect x="66" y="18" width="26" height="42" rx="3" fill="#00A84D" transform="rotate(-8 79 39)"/>'
          '<rect x="72" y="14" width="26" height="42" rx="3" fill="#2ECC71" transform="rotate(7 85 35)"/>'
          '<rect x="38" y="48" width="84" height="36" rx="8" fill="#8A5A33" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M38 58 h84" stroke="#5B3A17" stroke-width="3"/>'
          '<rect x="98" y="64" width="16" height="11" rx="3" fill="#F2C230"/>')
    return svg(b)


def career():
    b = '<rect width="160" height="100" fill="#DCEEFF"/>'
    b += ('<rect x="16" y="76" width="30" height="12" fill="#5B6B80"/>'
          '<rect x="46" y="62" width="30" height="26" fill="#0052A4"/>'
          '<rect x="76" y="48" width="30" height="40" fill="#EF7C1C"/>'
          '<rect x="106" y="34" width="30" height="54" fill="#00A84D"/>'
          '<line x1="121" y1="34" x2="121" y2="12" stroke="' + INK + '" stroke-width="3"/>'
          '<path d="M121 12 l16 5 -16 5 Z" fill="#E4572E"/>'
          '<path d="M31 76 l15 -14 M61 62 l15 -14 M91 48 l15 -14" stroke="#FFFFFF" stroke-width="2.5" stroke-dasharray="4 4"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" role="img">' + b + '</svg>')


def fulltime():
    b = ground("#F6C177")
    b += ('<circle cx="80" cy="48" r="30" fill="#FFFFFF" stroke="' + INK + '" stroke-width="3"/>'
          '<circle cx="80" cy="48" r="30" fill="none" stroke="#0052A4" stroke-width="7" stroke-dasharray="189" />'
          '<line x1="80" y1="48" x2="80" y2="30" stroke="' + INK + '" stroke-width="3.4" stroke-linecap="round"/>'
          '<line x1="80" y1="48" x2="94" y2="54" stroke="' + INK + '" stroke-width="3.4" stroke-linecap="round"/>'
          '<circle cx="80" cy="48" r="4" fill="#E4572E"/>')
    return svg(b)


def parttime():
    b = ground("#F6C177")
    b += ('<circle cx="80" cy="48" r="30" fill="#FFFFFF" stroke="' + INK + '" stroke-width="3"/>'
          '<path d="M80 18 a30 30 0 0 1 0 60 Z" fill="#EF7C1C" opacity="0.75"/>'
          '<line x1="80" y1="48" x2="80" y2="30" stroke="' + INK + '" stroke-width="3.4" stroke-linecap="round"/>'
          '<line x1="80" y1="48" x2="66" y2="56" stroke="' + INK + '" stroke-width="3.4" stroke-linecap="round"/>'
          '<circle cx="80" cy="48" r="4" fill="#E4572E"/>')
    return svg(b)


def retire():
    b = '<rect width="160" height="100" fill="#BDE3FF"/><circle cx="132" cy="18" r="10" fill="#FFE9A8"/>'
    b += ('<rect y="66" width="160" height="34" fill="#F6C177"/>'
          '<path d="M0 66 q20 -5 40 0 t40 0 t40 0 t40 0" fill="#4FB3E8"/>'
          '<path d="M44 30 L84 58 L24 58 Z" fill="#E4572E"/>'
          '<path d="M44 30 L84 58 L44 58 Z" fill="#FFFFFF"/>'
          '<line x1="44" y1="30" x2="44" y2="74" stroke="#8A5A33" stroke-width="3.4"/>'
          '<path d="M88 62 l30 -8 4 8 -30 8 Z" fill="#0052A4"/>'
          '<path d="M92 70 l-4 10 M118 62 l2 10" stroke="#0052A4" stroke-width="3.4" stroke-linecap="round"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" role="img">' + b + '</svg>')


def quit():
    b = ground("#B8D8EA")
    b += ('<rect x="56" y="14" width="48" height="66" fill="#8A5A33"/>'
          '<path d="M60 18 h30 v58 H60 Z" fill="#EF7C1C"/>'
          '<path d="M60 18 L34 28 v58 h26 Z" fill="#F2A03D" stroke="' + INK + '" stroke-width="2"/>'
          '<circle cx="52" cy="56" r="3" fill="#233044"/>'
          '<path d="M112 44 h22 M126 34 l12 10 -12 10" fill="none" stroke="#E4572E" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(b)


def boss():
    b = ground("#D9B98A")
    b += ('<rect x="86" y="26" width="22" height="34" rx="8" fill="#5B6B80" stroke="' + INK + '" stroke-width="2"/>'
          '<rect x="34" y="56" width="92" height="9" rx="3" fill="#8A5A33"/>'
          '<rect x="40" y="65" width="8" height="15" fill="#8A5A33"/><rect x="112" y="65" width="8" height="15" fill="#8A5A33"/>'
          '<rect x="62" y="46" width="36" height="11" rx="2" fill="#F2C230" stroke="' + INK + '" stroke-width="2"/>'
          '<path d="M68 51.5 h24" stroke="#8A5A00" stroke-width="2.6" stroke-linecap="round"/>')
    return svg(b)


def colleague():
    b = ground()
    b += person(56, 34, "#0052A4")
    b += person(104, 34, "#E4572E")
    b += ('<path d="M66 52 q14 10 28 0" fill="none" stroke="' + INK + '" stroke-width="3" stroke-linecap="round"/>'
          '<circle cx="80" cy="60" r="4.4" fill="#F2C29B" stroke="' + INK + '" stroke-width="2"/>')
    return svg(b)


def staff():
    b = ground("#B8D8EA")
    b += person(34, 44, "#00A84D", s=0.9)
    b += person(62, 36, "#0052A4", s=0.9)
    b += person(90, 36, "#EF7C1C", s=0.9)
    b += person(118, 44, "#996CAC", s=0.9)
    b += person(76, 52, "#E4572E", s=0.9)
    return svg(b)


IMGS = {
    "c1-unemployed.svg": unemployed(),
    "c2-earn.svg": earn(),
    "c3-salary.svg": salary(),
    "c4-career.svg": career(),
    "c5-fulltime.svg": fulltime(),
    "c6-parttime.svg": parttime(),
    "c7-retire.svg": retire(),
    "c8-quit.svg": quit(),
    "c9-boss.svg": boss(),
    "c10-colleague.svg": colleague(),
    "c11-staff.svg": staff(),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, body in IMGS.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(body)
    print("drew", len(IMGS), "images")
