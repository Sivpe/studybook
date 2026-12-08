#!/usr/bin/env python3
"""Flat SVG pictures for Unit 6 Economic Sectors (p.74), viewBox 0 0 160 100."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
INK = "#233044"
SKY = "#BDE3FF"


def svg(body, bg=SKY):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" '
            f'role="img"><rect width="160" height="100" fill="{bg}"/>{body}</svg>')


def ground(c="#8ED081", y=78):
    return f'<rect y="{y}" width="160" height="{100-y}" fill="{c}"/>'


def tree(x, y, s=1.0):
    return (f'<path d="M{x} {y-26*s} l{12*s} {18*s} h{-7*s} l{10*s} {15*s} h{-30*s} l{10*s} {-15*s} h{-7*s} Z" fill="#00A84D" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x-3*s}" y="{y+6*s}" width="{6*s}" height="{12*s}" fill="#8A5A33"/>')


def sector():
    b = ground("#F6C177")
    b += ('<circle cx="80" cy="46" r="30" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M80 46 L80 16 a30 30 0 0 1 26 15 Z" fill="#00A84D"/>'
          '<path d="M80 46 L106 31 a30 30 0 0 1 0 30 Z" fill="#0052A4"/>'
          '<path d="M80 46 L106 61 a30 30 0 0 1 -52 -15 Z" fill="#EF7C1C"/>'
          '<text x="84" y="34" font-size="9" font-weight="bold" fill="#FFFFFF" font-family="sans-serif">1</text>'
          '<text x="96" y="52" font-size="9" font-weight="bold" fill="#FFFFFF" font-family="sans-serif">2</text>'
          '<text x="70" y="60" font-size="9" font-weight="bold" fill="#FFFFFF" font-family="sans-serif">3</text>')
    return svg(b)


def rawmaterials():
    b = ground()
    b += tree(44, 66, 1.1)
    b += ('<circle cx="110" cy="60" r="20" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M96 56 q6 -6 12 0 q6 -6 12 0" fill="none" stroke="#9AA7B8" stroke-width="2"/>'
          '<path d="M96 64 q6 -6 12 0 q6 -6 12 0" fill="none" stroke="#9AA7B8" stroke-width="2"/>')
    return svg(b)


def agriculture():
    b = ('<circle cx="132" cy="18" r="10" fill="#FFE9A8"/>'
         + '<rect y="62" width="160" height="38" fill="#8ED081"/>'
         + '<path d="M0 70 h160 M0 84 h160" stroke="#5B8C4A" stroke-width="2"/>')
    b += ('<path d="M20 62 q4 -14 10 0 M40 62 q4 -14 10 0 M60 62 q4 -14 10 0 M80 62 q4 -14 10 0 M100 62 q4 -14 10 0 M120 62 q4 -14 10 0 M140 62 q4 -14 10 0" fill="none" stroke="#2E7D32" stroke-width="3" stroke-linecap="round"/>')
    return svg(b)


def forestry():
    b = ground()
    b += tree(34, 70, 1.15) + tree(80, 64, 1.3) + tree(126, 70, 1.15)
    return svg(b)


def mining():
    b = ('<rect width="160" height="60" fill="#BDE3FF"/>'
         '<rect y="60" width="160" height="40" fill="#8A5A33"/>'
         '<circle cx="128" cy="16" r="9" fill="#FFE9A8"/>')
    b += ('<line x1="52" y1="24" x2="96" y2="68" stroke="#5B3A17" stroke-width="6" stroke-linecap="round"/>'
          '<path d="M52 24 q-14 2 -14 14 M52 24 q2 14 14 14" fill="none" stroke="#233044" stroke-width="4" stroke-linecap="round"/>'
          '<path d="M110 84 l8 -8 8 8 -8 8 Z M126 90 l5 -5 5 5 -5 5 Z" fill="#233044"/>')
    return svg(b)


def industry():
    b = ('<rect width="160" height="100" fill="#DCEEFF"/>'
         '<rect y="76" width="160" height="24" fill="#5B6B80"/>')
    b += ('<rect x="28" y="44" width="80" height="32" fill="#E4572E" stroke="' + INK + '" stroke-width="2.5"/>'
          '<rect x="108" y="30" width="14" height="46" fill="#996CAC" stroke="' + INK + '" stroke-width="2.5"/>'
          '<rect x="126" y="38" width="12" height="38" fill="#996CAC" stroke="' + INK + '" stroke-width="2.5"/>'
          '<circle cx="48" cy="58" r="6" fill="#BDE3FF"/><circle cx="72" cy="58" r="6" fill="#BDE3FF"/><circle cx="94" cy="58" r="6" fill="#BDE3FF"/>'
          '<circle cx="118" cy="20" r="5" fill="#FFFFFF" opacity="0.85"/><circle cx="128" cy="12" r="4" fill="#FFFFFF" opacity="0.85"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" role="img">' + b + '</svg>')


def goods():
    b = ground("#B8D8EA")
    b += ('<path d="M48 44 h64 l-6 40 a6 6 0 0 1 -6 5 H60 a6 6 0 0 1 -6 -5 Z" fill="#EF7C1C" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M66 44 v-8 a14 12 0 0 1 28 0 v8" fill="none" stroke="' + INK + '" stroke-width="3"/>'
          '<path d="M74 62 q6 10 12 0" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>')
    return svg(b)


def services():
    b = ground()
    b += ('<path d="M28 40 h30 q4 0 4 4 v18 q0 4 -4 4 h-6 v16 q0 4 -4 4 h-10 q-4 0 -4 -4 V62 h-6 q-4 0 -4 -4 V44 q0 -4 4 -4Z" fill="#F2C29B" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M132 40 h-30 q-4 0 -4 4 v18 q0 4 4 4 h6 v16 q0 4 4 4 h10 q4 0 4 -4 V62 h6 q4 0 4 -4 V44 q0 -4 -4 -4Z" fill="#F2C29B" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M80 30 a11 11 0 0 1 11 11 l-11 9 -11 -9 a11 11 0 0 1 11 -11Z" fill="#E4572E"/>')
    return svg(b)


def customer():
    b = ground("#D9B98A")
    b += ('<circle cx="70" cy="36" r="13" fill="#F2C29B" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M52 74 a18 14 0 0 1 36 0 Z" fill="#0052A4" stroke="' + INK + '" stroke-width="2.5"/>'
          '<rect x="96" y="58" width="34" height="20" rx="3" fill="#EF7C1C" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M104 58 v-6 a9 8 0 0 1 18 0 v6" fill="none" stroke="' + INK + '" stroke-width="3"/>'
          '<circle cx="113" cy="68" r="4" fill="#FFC53D"/>')
    return svg(b)


def provide():
    b = ground()
    b += ('<path d="M18 42 h34 q4 0 4 4 v16 q0 4 -4 4 h-8 v14 q0 4 -4 4 h-10 q-4 0 -4 -4 V66 h-8 q-4 0 -4 -4 V46 q0 -4 4 -4Z" fill="#F2C29B" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M142 42 h-34 q-4 0 -4 4 v16 q0 4 4 4 h8 v14 q0 4 4 4 h10 q4 0 4 -4 V66 h8 q4 0 4 -4 V46 q0 -4 -4 -4Z" fill="#F2C29B" stroke="' + INK + '" stroke-width="2.5"/>'
          '<rect x="66" y="40" width="28" height="20" rx="3" fill="#F2C230" stroke="#C9930A" stroke-width="2.5"/>'
          '<path d="M66 46 h28 M80 40 v20" stroke="#C9930A" stroke-width="2.5"/>')
    return svg(b)


IMGS = {
    "c1-sector.svg": sector(),
    "c2-rawmaterials.svg": rawmaterials(),
    "c3-agriculture.svg": agriculture(),
    "c4-forestry.svg": forestry(),
    "c5-mining.svg": mining(),
    "c6-industry.svg": industry(),
    "c7-goods.svg": goods(),
    "c8-services.svg": services(),
    "c9-customer.svg": customer(),
    "c10-provide.svg": provide(),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, body in IMGS.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(body)
    print("drew", len(IMGS), "images")
