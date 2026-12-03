#!/usr/bin/env python3
"""Flat SVG pictures for Unit 6 Daydreamer Words (pp.72-73), viewBox 0 0 160 100."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
INK = "#233044"
SKY = "#BDE3FF"


def svg(body, bg=SKY):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" '
            f'role="img"><rect width="160" height="100" fill="{bg}"/>{body}</svg>')


def ground(c="#8ED081", y=78):
    return f'<rect y="{y}" width="160" height="{100-y}" fill="{c}"/>'


def daydream():
    b = ground("#F6C177")
    b += ('<circle cx="52" cy="62" r="13" fill="#F2C29B" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M38 58 a14 10 0 0 1 28 0 l0 -4 a10 8 0 0 0 -20 -2 Z" fill="#5B3A17"/>'
          '<circle cx="74" cy="48" r="4" fill="#FFFFFF"/>'
          '<circle cx="84" cy="40" r="5.4" fill="#FFFFFF"/>'
          '<path d="M84 14 q6 -8 14 -4 q10 -6 15 3 q8 2 6 10 q2 8 -7 9 H88 q-8 -1 -7 -9 q-4 -5 3 -9Z" fill="#FFFFFF" stroke="#9AA7B8" stroke-width="2"/>'
          '<path d="M102 17 l2.2 4.6 5 .7 -3.6 3.5 .9 5 -4.5 -2.4 -4.5 2.4 .9 -5 -3.6 -3.5 5 -.7 Z" fill="#FFC53D"/>')
    return svg(b)


def instead():
    b = ground()
    b += ('<path d="M28 34 h66 M82 24 l14 10 -14 10" fill="none" stroke="#9AA7B8" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
          '<path d="M132 66 H66 M78 56 L64 66 l14 10" fill="none" stroke="#E4572E" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(b)


def palace():
    b = ground()
    b += ('<rect x="52" y="44" width="56" height="36" fill="#FDF6E3" stroke="' + INK + '" stroke-width="2.5"/>'
          '<rect x="30" y="52" width="20" height="28" fill="#FDF6E3" stroke="' + INK + '" stroke-width="2.5"/>'
          '<rect x="110" y="52" width="20" height="28" fill="#FDF6E3" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M26 52 a14 12 0 0 1 28 0 Z" fill="#996CAC"/>'
          '<path d="M106 52 a14 12 0 0 1 28 0 Z" fill="#996CAC"/>'
          '<path d="M62 44 a18 15 0 0 1 36 0 Z" fill="#996CAC"/>'
          '<path d="M74 22 l3 5 3 -6 3 6 3 -5 1 8 H73 Z" fill="#FFC53D" stroke="#C9930A" stroke-width="1.6"/>'
          '<rect x="74" y="62" width="12" height="18" rx="6" fill="#8A5A33"/>'
          '<rect x="36" y="60" width="8" height="9" rx="4" fill="#4FB3E8"/><rect x="116" y="60" width="8" height="9" rx="4" fill="#4FB3E8"/>')
    return svg(b)


def design():
    b = '<rect width="160" height="100" fill="#DCEEFF"/>'
    b += ('<rect x="24" y="16" width="112" height="68" rx="4" fill="#FFFFFF" stroke="#0052A4" stroke-width="2.5"/>'
          '<path d="M40 68 V46 l16 -10 16 10 v22 Z" fill="none" stroke="#0052A4" stroke-width="2.5"/>'
          '<path d="M86 36 h34 M86 46 h34 M86 56 h24" stroke="#9AA7B8" stroke-width="3" stroke-linecap="round"/>'
          '<line x1="98" y1="88" x2="124" y2="62" stroke="#EF7C1C" stroke-width="5" stroke-linecap="round"/>'
          '<path d="M124 62 l6 -2 -2 6 Z" fill="#233044"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" role="img">' + b + '</svg>')


def suggest():
    b = ground("#FCE4EC")
    b += ('<path d="M34 24 h72 a10 10 0 0 1 10 10 v22 a10 10 0 0 1 -10 10 H62 L44 82 V66 h-10 a10 10 0 0 1 -10 -10 V34 a10 10 0 0 1 10 -10Z" fill="#FFFFFF" stroke="' + INK + '" stroke-width="2.5"/>'
          '<path d="M70 32 a9 9 0 0 1 4 17 c-1 1 -2 2 -2 4 h-4 c0 -2 -1 -3 -2 -4 a9 9 0 0 1 4 -17Z" fill="#FFC53D" stroke="#C9930A" stroke-width="2"/>'
          '<rect x="66" y="54" width="8" height="4" rx="2" fill="#5B6B80"/>')
    return svg(b)


def contact():
    b = ground("#B8D8EA")
    b += ('<rect x="58" y="12" width="44" height="76" rx="9" fill="#233044"/>'
          '<rect x="63" y="20" width="34" height="54" rx="3" fill="#BDE3FF"/>'
          '<path d="M67 28 h20 a5 5 0 0 1 5 5 v8 a5 5 0 0 1 -5 5 h-14 l-6 6 Z" fill="#FFFFFF"/>'
          '<path d="M67 60 h26 M67 67 h18" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity="0.85"/>'
          '<circle cx="80" cy="81" r="3.4" fill="#5B6B80"/>')
    return svg(b)


def successful():
    b = ground("#F6C177")
    b += ('<path d="M58 18 h44 v16 a22 20 0 0 1 -44 0 Z" fill="#FFC53D" stroke="#C9930A" stroke-width="2.5"/>'
          '<path d="M58 24 q-16 -2 -13 10 q2 10 16 8 M102 24 q16 -2 13 10 q-2 10 -16 8" fill="none" stroke="#C9930A" stroke-width="4"/>'
          '<path d="M80 24 l2.6 5.4 5.9 .8 -4.3 4.1 1 5.9 -5.2 -2.8 -5.2 2.8 1 -5.9 -4.3 -4.1 5.9 -.8 Z" fill="#E4572E"/>'
          '<rect x="74" y="54" width="12" height="10" fill="#C9930A"/>'
          '<rect x="62" y="64" width="36" height="8" rx="3" fill="#8A5A33"/>')
    return svg(b)


def librarian():
    b = ground("#D9B98A")
    b += ('<rect x="28" y="18" width="104" height="60" fill="#8A5A33"/>'
          '<rect x="34" y="24" width="92" height="22" fill="#5B3A17"/>'
          '<rect x="38" y="27" width="10" height="16" fill="#E4572E"/><rect x="50" y="27" width="10" height="16" fill="#0052A4"/><rect x="62" y="27" width="10" height="16" fill="#00A84D"/><rect x="76" y="27" width="10" height="16" fill="#EF7C1C"/><rect x="88" y="27" width="10" height="16" fill="#996CAC"/><rect x="100" y="27" width="10" height="16" fill="#F2C230"/><rect x="112" y="27" width="10" height="16" fill="#4FB3E8"/>'
          '<rect x="34" y="50" width="92" height="22" fill="#5B3A17"/>'
          '<rect x="42" y="53" width="10" height="16" fill="#0052A4"/><rect x="54" y="53" width="10" height="16" fill="#E4572E"/><rect x="70" y="53" width="10" height="16" fill="#F2C230"/><rect x="82" y="53" width="10" height="16" fill="#996CAC"/><rect x="98" y="53" width="10" height="16" fill="#00A84D"/>')
    return svg(b)


def technology():
    b = ground("#3A4767")
    b += ('<rect x="36" y="20" width="88" height="54" rx="6" fill="#233044"/>'
          '<rect x="43" y="27" width="74" height="40" rx="3" fill="#BDE3FF"/>'
          '<circle cx="62" cy="47" r="6" fill="#E4572E"/><circle cx="98" cy="47" r="6" fill="#0052A4"/><circle cx="80" cy="36" r="5" fill="#00A84D"/>'
          '<path d="M67 44 L75 39 M93 44 L85 39 M68 47 h24" stroke="#233044" stroke-width="2.4"/>'
          '<rect x="72" y="74" width="16" height="7" fill="#5B6B80"/><rect x="58" y="81" width="44" height="6" rx="3" fill="#5B6B80"/>')
    return svg(b, "#2E3A5C")


def neighbourhood():
    b = ('<circle cx="136" cy="16" r="9" fill="#FFE9A8"/>')
    b += ground()
    b += ('<g stroke="' + INK + '" stroke-width="2.2">'
          '<rect x="16" y="48" width="30" height="24" fill="#FDF6E3"/><path d="M12 48 L31 34 L50 48 Z" fill="#E4572E"/>'
          '<rect x="62" y="42" width="34" height="30" fill="#FFFFFF"/><path d="M58 42 L79 28 L100 42 Z" fill="#0052A4"/>'
          '<rect x="112" y="48" width="30" height="24" fill="#FDF6E3"/><path d="M108 48 L127 34 L146 48 Z" fill="#00A84D"/></g>'
          '<rect x="26" y="58" width="9" height="14" fill="#8A5A33"/><rect x="75" y="56" width="9" height="16" fill="#8A5A33"/><rect x="122" y="58" width="9" height="14" fill="#8A5A33"/>'
          '<circle cx="54" cy="56" r="9" fill="#00A84D"/><rect x="52" y="62" width="4" height="10" fill="#8A5A33"/>')
    return svg(b)


IMGS = {
    "c1-daydream.svg": daydream(),
    "c2-instead.svg": instead(),
    "c3-palace.svg": palace(),
    "c4-design.svg": design(),
    "c5-suggest.svg": suggest(),
    "c6-contact.svg": contact(),
    "c7-successful.svg": successful(),
    "c8-librarian.svg": librarian(),
    "c9-technology.svg": technology(),
    "c10-neighbourhood.svg": neighbourhood(),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, body in IMGS.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(body)
    print("drew", len(IMGS), "images")
