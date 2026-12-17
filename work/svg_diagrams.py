"""Reusable offline SVG visual diagrams for Drive Luxembourg lessons & quiz."""

def _wrap(body, w=280, h=190, viewbox=None):
    vb = viewbox or f"0 0 {w} {h}"
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" aria-hidden="true">{body}</svg>'


def _car(x, y, rot, color, label):
    return (
        f'<g transform="translate({x},{y}) rotate({rot})">'
        f'<rect x="-13" y="-22" width="26" height="44" rx="7" fill="{color}" stroke="#0b222c" stroke-width="2"/>'
        f'<rect x="-9" y="-12" width="18" height="10" rx="2" fill="#d9eef5" opacity=".9"/>'
        f'<rect x="-9" y="8" width="18" height="7" rx="2" fill="#d9eef5" opacity=".65"/>'
        f'<circle cx="-8" cy="-21" r="2.2" fill="#ffe66d"/><circle cx="8" cy="-21" r="2.2" fill="#ffe66d"/>'
        f'<g transform="rotate({-rot})"><circle cx="0" cy="2" r="9.5" fill="#fff" stroke="#0b222c" stroke-width="1.6"/>'
        f'<text x="0" y="5.5" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="11" fill="#0b222c">{label}</text></g>'
        f'</g>'
    )


def _road_cross(w=280, h=200):
    return (
        f'<rect width="{w}" height="{h}" rx="10" fill="#dbe8df"/>'
        f'<rect x="104" y="0" width="72" height="{h}" fill="#45555e"/>'
        f'<rect x="0" y="64" width="{w}" height="72" fill="#45555e"/>'
        f'<line x1="140" y1="0" x2="140" y2="60" stroke="#fff" stroke-width="2" stroke-dasharray="7 6"/>'
        f'<line x1="140" y1="140" x2="140" y2="{h}" stroke="#fff" stroke-width="2" stroke-dasharray="7 6"/>'
        f'<line x1="0" y1="100" x2="100" y2="100" stroke="#fff" stroke-width="2" stroke-dasharray="7 6"/>'
        f'<line x1="180" y1="100" x2="{w}" y2="100" stroke="#fff" stroke-width="2" stroke-dasharray="7 6"/>'
    )


def _b1(x, y):
    return f'<g transform="translate({x},{y})"><polygon points="-11,-9 11,-9 0,11" fill="#fff" stroke="#d94841" stroke-width="3.2"/></g>'


def _b2(x, y):
    return (
        f'<g transform="translate({x},{y})">'
        f'<polygon points="-6,-11 6,-11 11,-6 11,6 6,11 -6,11 -11,6 -11,-6" fill="#d94841" stroke="#fff" stroke-width="1.5"/>'
        f'<text x="0" y="3.2" text-anchor="middle" font-family="Arial,sans-serif" font-weight="900" font-size="6.8" fill="#fff">STOP</text></g>'
    )


def _b3(x, y):
    return (
        f'<g transform="translate({x},{y})">'
        f'<polygon points="0,-12 12,0 0,12 -12,0" fill="#fff" stroke="#111827" stroke-width="1.5"/>'
        f'<polygon points="0,-7.5 7.5,0 0,7.5 -7.5,0" fill="#f2c400" stroke="#111827" stroke-width="1"/>'
        f'</g>'
    )


def _arrow_defs():
    return (
        '<defs>'
        '<marker id="ah-g" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><polygon points="0 0,7 3.5,0 7" fill="#00b894"/></marker>'
        '<marker id="ah-y" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><polygon points="0 0,7 3.5,0 7" fill="#f39c12"/></marker>'
        '<marker id="ah-r" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><polygon points="0 0,7 3.5,0 7" fill="#e74c3c"/></marker>'
        '<marker id="ah-b" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><polygon points="0 0,7 3.5,0 7" fill="#3498db"/></marker>'
        '</defs>'
    )


def _officer_base():
    return (
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        # cap + head + torso + legs
        '<rect x="97" y="18" width="26" height="8" rx="3" fill="#0c2d48"/>'
        '<rect x="94" y="25" width="32" height="4" rx="1" fill="#f1c40f"/>'
        '<circle cx="110" cy="39" r="11" fill="#f3c6a5" stroke="#0c2d48" stroke-width="1.5"/>'
        '<rect x="95" y="52" width="30" height="42" rx="7" fill="#0c2d48"/>'
        '<rect x="97" y="60" width="26" height="24" rx="3" fill="#d8f028"/>'
        '<line x1="97" y1="71" x2="123" y2="71" stroke="#fff" stroke-width="3"/>'
        '<rect x="99" y="94" width="9" height="34" rx="3" fill="#1b3a4b"/>'
        '<rect x="112" y="94" width="9" height="34" rx="3" fill="#1b3a4b"/>'
    )


def build_svg_library():
    svgs = {}

    # === 1. POLICE HAND GESTURES (ART. 115) ===
    svgs["police-vertical"] = _wrap(
        _officer_base()
        + '<path d="M124 58 L138 22" stroke="#0c2d48" stroke-width="9" stroke-linecap="round"/>'
        + '<circle cx="140" cy="18" r="5" fill="#f3c6a5"/>'
        + '<path d="M96 58 L88 86" stroke="#0c2d48" stroke-width="9" stroke-linecap="round"/>'
        + '<g class="svg-quiz-hide"><rect x="150" y="16" width="58" height="24" rx="6" fill="#d94841"/>'
        + '<text x="179" y="32" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="11" fill="#fff">STOP ALL</text></g>',
        220, 140
    )

    svgs["police-horizontal"] = _wrap(
        _officer_base()
        + '<path d="M95 58 L46 58" stroke="#0c2d48" stroke-width="9" stroke-linecap="round"/>'
        + '<path d="M125 58 L174 58" stroke="#0c2d48" stroke-width="9" stroke-linecap="round"/>'
        + '<circle cx="43" cy="58" r="5" fill="#f3c6a5"/><circle cx="177" cy="58" r="5" fill="#f3c6a5"/>'
        + '<g class="svg-quiz-hide"><rect x="14" y="102" width="192" height="26" rx="6" fill="#092c3c"/>'
        + '<text x="110" y="119" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10.5" fill="#fff">Front/Back STOP · Sides FLOW</text></g>',
        220, 140
    )

    svgs["police-equerre"] = _wrap(
        _officer_base()
        # viewer right = officer's left arm stretched horizontally; viewer left = officer's right arm bent at 90°
        + '<path d="M125 58 L176 58" stroke="#0c2d48" stroke-width="9" stroke-linecap="round"/>'
        + '<circle cx="180" cy="58" r="5" fill="#f3c6a5"/>'
        + '<path d="M95 58 L64 58 L64 28" fill="none" stroke="#0c2d48" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<circle cx="64" cy="24" r="5" fill="#f3c6a5"/>'
        + '<g class="svg-quiz-hide"><rect x="14" y="102" width="192" height="26" rx="6" fill="#008f7b"/>'
        + '<text x="110" y="119" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10.5" fill="#fff">PROCEED (open direction)</text></g>',
        220, 140
    )

    svgs["police-speed"] = _wrap(
        _officer_base()
        + '<path d="M125 58 L168 58" stroke="#0c2d48" stroke-width="9" stroke-linecap="round"/>'
        + '<path d="M144 43 Q166 34 188 43 M150 37 L142 43 L151 47 M182 37 L190 43 L181 47" fill="none" stroke="#008f7b" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M95 58 L54 70" stroke="#0c2d48" stroke-width="9" stroke-linecap="round"/>'
        + '<path d="M44 50 V86 M39 56 L44 48 L49 56 M39 80 L44 88 L49 80" fill="none" stroke="#d89a26" stroke-width="3" stroke-linecap="round"/>'
        + '<g class="svg-quiz-hide"><text x="34" y="116" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#a87010">SLOW</text>'
        + '<text x="176" y="116" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#008f7b">SPEED UP</text></g>',
        220, 140
    )

    svgs["police-whistle"] = _wrap(
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        '<path d="M55 72 a22 22 0 1 0 38 -15 h28 v-14 h-44 a22 22 0 0 0 -22 29 z" fill="#0c2d48"/>'
        '<circle cx="77" cy="74" r="9" fill="#eef4f2"/>'
        '<path d="M132 45 q14 14 0 28 M146 37 q20 22 0 44 M160 30 q26 29 0 58" fill="none" stroke="#d94841" stroke-width="4" stroke-linecap="round"/>'
        '<g class="svg-quiz-hide"><rect x="20" y="106" width="180" height="24" rx="6" fill="#d94841"/>'
        '<text x="110" y="122" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10.5" fill="#fff">Repeated blasts = STOP</text></g>',
        220, 140
    )

    svgs["police-halte"] = _wrap(
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        '<rect x="66" y="82" width="12" height="44" rx="4" fill="#374151"/>'
        '<circle cx="72" cy="52" r="34" fill="#d94841" stroke="#fff" stroke-width="4"/>'
        '<text x="72" y="49" text-anchor="middle" font-family="Arial,sans-serif" font-weight="900" font-size="12" fill="#fff">HALTE</text>'
        '<text x="72" y="63" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10.5" fill="#fff">POLICE</text>'
        '<path d="M132 76 L170 42" stroke="#1f2937" stroke-width="8" stroke-linecap="round"/>'
        '<circle cx="174" cy="38" r="14" fill="#d94841" opacity=".25"/><circle cx="174" cy="38" r="8" fill="#d94841"/>'
        '<path d="M148 26 Q174 16 196 32" fill="none" stroke="#d94841" stroke-width="3" stroke-dasharray="4 3"/>'
        '<g class="svg-quiz-hide"><text x="162" y="102" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10" fill="#102d38">Swinging red light</text>'
        '<text x="162" y="116" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10.5" fill="#d94841">= COMPULSORY STOP</text></g>',
        220, 140
    )

    # === 2. SPECIAL TRAFFIC, LANE, CYCLE & TRAM LIGHTS (ART. 109) ===
    svgs["light-red-arrow"] = _wrap(
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        '<rect x="52" y="14" width="44" height="112" rx="9" fill="#182228"/>'
        '<circle cx="74" cy="36" r="12" fill="#3b2224"/>'
        '<circle cx="74" cy="70" r="12" fill="#3c331e"/>'
        '<circle cx="74" cy="104" r="12" fill="#1dd1a1"/>'
        '<rect x="102" y="18" width="40" height="36" rx="8" fill="#182228"/>'
        '<path d="M111 36 H131 M123 28 L132 36 L123 44" fill="none" stroke="#ff5252" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<g class="svg-quiz-hide"><text x="158" y="84" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="11" fill="#008f7b">Straight OK</text>'
        '<text x="158" y="102" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="11" fill="#d94841">NO right turn</text></g>',
        220, 140
    )

    svgs["light-green-arrow"] = _wrap(
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        '<rect x="52" y="14" width="44" height="112" rx="9" fill="#182228"/>'
        '<circle cx="74" cy="36" r="12" fill="#ff5252"/>'
        '<circle cx="74" cy="70" r="12" fill="#3c331e"/>'
        '<circle cx="74" cy="104" r="12" fill="#193b32"/>'
        '<rect x="102" y="86" width="40" height="36" rx="8" fill="#182228"/>'
        '<path d="M111 104 H131 M123 96 L132 104 L123 112" fill="none" stroke="#1dd1a1" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<g class="svg-quiz-hide"><text x="158" y="48" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="11" fill="#d94841">Straight STOP</text>'
        '<text x="158" y="66" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="11" fill="#008f7b">Right turn OK</text></g>',
        220, 140
    )

    svgs["light-overhead"] = _wrap(
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        '<rect x="10" y="24" width="200" height="12" fill="#64748b"/>'
        # Red X
        '<rect x="20" y="34" width="52" height="52" rx="7" fill="#182228"/>'
        '<path d="M33 47 L59 73 M59 47 L33 73" stroke="#ff5252" stroke-width="6" stroke-linecap="round"/>'
        # Flashing Amber oblique arrow
        '<rect x="84" y="34" width="52" height="52" rx="7" fill="#182228"/>'
        '<path d="M98 48 L122 72 M110 72 H123 V59" fill="none" stroke="#feca57" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
        # Green down arrow
        '<rect x="148" y="34" width="52" height="52" rx="7" fill="#182228"/>'
        '<path d="M174 44 V74 M163 63 L174 75 L185 63" fill="none" stroke="#1dd1a1" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
        '<g class="svg-quiz-hide"><text x="46" y="106" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#d94841">Closed</text>'
        '<text x="110" y="106" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#b47b11">Vacate lane</text>'
        '<text x="174" y="106" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#008f7b">Open</text></g>',
        220, 140
    )

    svgs["light-cycle-red"] = _wrap(
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        '<rect x="44" y="16" width="42" height="108" rx="8" fill="#182228"/>'
        '<circle cx="65" cy="38" r="11" fill="#ff5252"/>'
        '<circle cx="65" cy="70" r="11" fill="#3c331e"/>'
        '<circle cx="65" cy="102" r="11" fill="#193b32"/>'
        '<rect x="96" y="38" width="58" height="64" rx="8" fill="#182228" stroke="#f39c12" stroke-width="2" stroke-dasharray="5 3"/>'
        # simple orange bike + arrow
        '<circle cx="111" cy="74" r="7" fill="none" stroke="#ffa502" stroke-width="2.5"/>'
        '<circle cx="137" cy="74" r="7" fill="none" stroke="#ffa502" stroke-width="2.5"/>'
        '<path d="M111 74 L122 61 L133 74 M122 61 H134" fill="none" stroke="#ffa502" stroke-width="2.5"/>'
        '<path d="M114 91 H136 M129 85 L137 91 L129 97" fill="none" stroke="#ffa502" stroke-width="3" stroke-linecap="round"/>'
        '<g class="svg-quiz-hide"><text x="184" y="64" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#b47b11">Cyclists</text>'
        '<text x="184" y="78" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#b47b11">may turn</text>'
        '<text x="184" y="92" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="9.5" fill="#102d38">(yielding)</text></g>',
        220, 140
    )

    svgs["light-rail-red"] = _wrap(
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        '<rect x="66" y="18" width="88" height="44" rx="8" fill="#182228"/>'
        '<circle cx="90" cy="40" r="13" fill="#ff5252" stroke="#ff9f9f" stroke-width="2"/>'
        '<circle cx="130" cy="40" r="13" fill="#ff5252" opacity=".45"/>'
        '<path d="M84 74 L136 116 M136 74 L84 116" stroke="#d94841" stroke-width="11" stroke-linecap="round"/>'
        '<path d="M84 74 L136 116 M136 74 L84 116" stroke="#fff" stroke-width="5" stroke-dasharray="10 10"/>'
        '<text class="svg-quiz-hide" x="110" y="133" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10.5" fill="#d94841">Flashing red = DO NOT ENTER</text>',
        220, 140
    )

    svgs["light-tram-bars"] = _wrap(
        '<rect width="220" height="140" rx="10" fill="#eef4f2"/>'
        # 4 boxes: Stop bar, Disc, Vertical/Oblique Go, Triangle Yield
        '<rect x="12" y="18" width="44" height="44" rx="7" fill="#182228"/>'
        '<line x1="22" y1="40" x2="46" y2="40" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        '<text class="svg-quiz-hide" x="34" y="78" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#d94841">STOP</text>'

        '<rect x="64" y="18" width="44" height="44" rx="7" fill="#182228"/>'
        '<circle cx="86" cy="40" r="9" fill="#fff"/>'
        '<text class="svg-quiz-hide" x="86" y="78" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#b47b11">AMBER</text>'

        '<rect x="116" y="18" width="44" height="44" rx="7" fill="#182228"/>'
        '<line x1="138" y1="27" x2="138" y2="53" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        '<text class="svg-quiz-hide" x="138" y="78" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#008f7b">GO</text>'

        '<rect x="166" y="18" width="46" height="44" rx="7" fill="#182228"/>'
        '<line x1="178" y1="27" x2="178" y2="53" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
        '<polygon points="187,32 205,32 196,49" fill="none" stroke="#fff" stroke-width="3.2"/>'
        '<text class="svg-quiz-hide" x="189" y="78" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#1784b5">GO+YIELD</text>'
        '<g class="svg-quiz-hide"><text x="110" y="112" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10" fill="#102d38">Bus &amp; Tram white/yellow signals</text>'
        '<text x="110" y="126" text-anchor="middle" font-family="Arial,sans-serif" font-size="9.5" fill="#607580">Oblique bar = go left or right</text></g>',
        220, 140
    )

    # === 3. ROAD MARKINGS & 4 CROSSINGS (ART. 110 & 142) ===
    svgs["mark-lines"] = _wrap(
        '<rect width="260" height="140" rx="10" fill="#45555e"/>'
        # 4 horizontal strips
        '<line x1="14" y1="24" x2="104" y2="24" stroke="#fff" stroke-width="4.5"/>'
        '<text class="svg-quiz-hide" x="114" y="27.5" font-family="Arial,sans-serif" font-weight="700" font-size="9.5" fill="#fff">Continuous: DO NOT cross</text>'

        '<line x1="14" y1="54" x2="104" y2="54" stroke="#fff" stroke-width="4" stroke-dasharray="12 8"/>'
        '<text class="svg-quiz-hide" x="114" y="57.5" font-family="Arial,sans-serif" font-weight="700" font-size="9.5" fill="#fff">Broken: cross if safe</text>'

        '<line x1="14" y1="81" x2="104" y2="81" stroke="#fff" stroke-width="3.5"/>'
        '<line x1="14" y1="89" x2="104" y2="89" stroke="#fff" stroke-width="3.5" stroke-dasharray="12 8"/>'
        '<text class="svg-quiz-hide" x="114" y="88.5" font-family="Arial,sans-serif" font-weight="700" font-size="9.5" fill="#85dac5">Double: obey YOUR side</text>'

        '<line x1="14" y1="118" x2="104" y2="118" stroke="#facc15" stroke-width="4.5"/>'
        '<text class="svg-quiz-hide" x="114" y="121.5" font-family="Arial,sans-serif" font-weight="700" font-size="9.5" fill="#fde047">Yellow: overrides white</text>',
        260, 140
    )

    svgs["mark-stop-yield"] = _wrap(
        '<rect width="260" height="140" rx="10" fill="#45555e"/>'
        # Left half: STOP line
        '<rect x="20" y="56" width="95" height="9" fill="#fff"/>'
        '<g class="svg-quiz-hide"><text x="67" y="42" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10.2" fill="#fff">STOP (B,2a / lights)</text>'
        '<text x="67" y="92" text-anchor="middle" font-family="Arial,sans-serif" font-size="10" fill="#d9eef5">Full stop before line</text></g>'
        '<line x1="130" y1="14" x2="130" y2="126" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/>'
        # Right half: Shark teeth
        '<polygon points="150,56 164,56 157,70" fill="#fff"/>'
        '<polygon points="172,56 186,56 179,70" fill="#fff"/>'
        '<polygon points="194,56 208,56 201,70" fill="#fff"/>'
        '<polygon points="216,56 230,56 223,70" fill="#fff"/>'
        '<g class="svg-quiz-hide"><text x="195" y="42" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="11" fill="#fff">Shark teeth (B,1)</text>'
        '<text x="195" y="92" text-anchor="middle" font-family="Arial,sans-serif" font-size="10" fill="#d9eef5">Yield; stop if needed</text></g>',
        260, 140
    )

    svgs["cross-zebra"] = _wrap(
        '<rect width="220" height="125" rx="10" fill="#45555e"/>'
        + ''.join(f'<rect x="{24+i*28}" y="30" width="16" height="64" fill="#fff"/>' for i in range(6))
        + '<rect x="12" y="8" width="44" height="18" rx="4" fill="#0d5ca6"/><text x="34" y="21" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#fff">E,11a</text>'
        + '<text class="svg-quiz-hide" x="138" y="21" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#85dac5">STOP for pedestrians</text>',
        220, 125
    )

    svgs["cross-combined"] = _wrap(
        '<rect width="220" height="125" rx="10" fill="#45555e"/>'
        '<rect x="20" y="34" width="180" height="24" fill="#b93a32"/>'
        + ''.join(f'<rect x="{22+i*26}" y="31" width="14" height="5" fill="#fff"/><rect x="{22+i*26}" y="55" width="14" height="5" fill="#fff"/>' for i in range(7))
        + ''.join(f'<rect x="{24+i*28}" y="66" width="16" height="44" fill="#fff"/>' for i in range(6))
        + '<rect x="12" y="8" width="44" height="18" rx="4" fill="#0d5ca6"/><text x="34" y="21" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#fff">E,11b</text>'
        + '<text class="svg-quiz-hide" x="138" y="21" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#85dac5">STOP for BOTH</text>',
        220, 125
    )

    svgs["cross-cycle"] = _wrap(
        '<rect width="220" height="125" rx="10" fill="#45555e"/>'
        '<rect x="20" y="42" width="180" height="42" fill="#b93a32"/>'
        '<line x1="20" y1="42" x2="200" y2="42" stroke="#fff" stroke-width="4"/>'
        '<line x1="20" y1="84" x2="200" y2="84" stroke="#fff" stroke-width="4"/>'
        + _b1(36, 18)
        + '<text class="svg-quiz-hide" x="134" y="21" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#fde047">Read B,1 or B,2a!</text>'
        + '<text class="svg-quiz-hide" x="110" y="68" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="12" fill="#fff">CYCLES ONLY</text>',
        220, 125
    )

    svgs["cross-gue"] = _wrap(
        '<rect width="220" height="125" rx="10" fill="#45555e"/>'
        + ''.join(f'<rect x="{22+i*26}" y="42" width="14" height="12" fill="#fff"/><rect x="{22+i*26}" y="76" width="14" height="12" fill="#fff"/>' for i in range(7))
        + '<text class="svg-quiz-hide" x="110" y="21" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="10" fill="#f3bc5f">Ford (gué) · Broken squares</text>'
        + '<text class="svg-quiz-hide" x="110" y="109" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10" fill="#fff">Users yield (drive prudently)</text>',
        220, 125
    )

    # === 4. PRIORITY INTERSECTION SCENARIOS (LESSON 2 + QUIZ) ===
    svgs["prio-right"] = _wrap(
        _arrow_defs() + _road_cross()
        + '<path d="M158 148 V52" stroke="#00b894" stroke-width="3.2" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M214 82 H90" stroke="#f39c12" stroke-width="3.2" fill="none" marker-end="url(#ah-y)"/>'
        + _car(158, 165, 0, "#008f7b", "A")
        + _car(230, 82, -90, "#d89a26", "B")
        + '<text x="10" y="188" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#102d38">Unsigned</text>',
        280, 200
    )

    svgs["prio-bend"] = _wrap(
        _arrow_defs() + _road_cross()
        # thick priority curve highlighted subtly on pavement
        + '<path d="M140 200 V106 Q140 100 134 100 H0" fill="none" stroke="#facc15" stroke-width="5" opacity=".45"/>'
        # signs: B3+cfg for A, B3+cfg for C, B1+cfg for B
        + _b3(188, 154) + '<rect x="177" y="168" width="22" height="22" rx="3" fill="#fff" stroke="#111" stroke-width="1.3"/><path d="M188 188 V179 H179" fill="none" stroke="#111" stroke-width="4"/><line x1="188" y1="170" x2="188" y2="175" stroke="#111" stroke-width="1.6"/><line x1="192" y1="179" x2="197" y2="179" stroke="#111" stroke-width="1.6"/>'
        + _b1(92, 34) + '<rect x="83" y="46" width="18" height="18" rx="2.5" fill="#fff" stroke="#111" stroke-width="1.2"/><path d="M92 48 V55 H99" fill="none" stroke="#111" stroke-width="3.2"/><line x1="92" y1="59" x2="92" y2="62" stroke="#111" stroke-width="1.3"/><line x1="85" y1="55" x2="88" y2="55" stroke="#111" stroke-width="1.3"/>'
        + _b3(74, 150) + '<rect x="65" y="164" width="18" height="18" rx="2.5" fill="#fff" stroke="#111" stroke-width="1.2"/><path d="M74 180 V173 H81" fill="none" stroke="#111" stroke-width="3.2"/><line x1="74" y1="166" x2="74" y2="169" stroke="#111" stroke-width="1.3"/><line x1="67" y1="173" x2="70" y2="173" stroke="#111" stroke-width="1.3"/>'
        # arrows
        + '<path d="M158 148 V105 Q158 84 134 84 H66" stroke="#00b894" stroke-width="3" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M122 52 V146" stroke="#e74c3c" stroke-width="3" fill="none" marker-end="url(#ah-r)"/>'
        + '<path d="M62 118 H206" stroke="#3498db" stroke-width="3" fill="none" marker-end="url(#ah-b)"/>'
        + _car(158, 166, 0, "#008f7b", "A")
        + _car(122, 34, 180, "#d94841", "B")
        + _car(44, 118, 90, "#1784b5", "C"),
        280, 200
    )

    svgs["prio-bend-oppose"] = _wrap(
        _arrow_defs() + _road_cross()
        + '<path d="M140 200 V106 Q140 100 146 100 H280" fill="none" stroke="#facc15" stroke-width="5" opacity=".45"/>'
        + _b3(188, 154) + '<rect x="177" y="168" width="22" height="22" rx="3" fill="#fff" stroke="#111" stroke-width="1.3"/><path d="M188 188 V179 H197" fill="none" stroke="#111" stroke-width="4"/><line x1="188" y1="170" x2="188" y2="175" stroke="#111" stroke-width="1.6"/><line x1="179" y1="179" x2="184" y2="179" stroke="#111" stroke-width="1.6"/>'
        + _b3(198, 34) + '<rect x="189" y="46" width="18" height="18" rx="2.5" fill="#fff" stroke="#111" stroke-width="1.2"/><path d="M198 62 V55 H191" fill="none" stroke="#111" stroke-width="3.2"/><line x1="198" y1="48" x2="198" y2="51" stroke="#111" stroke-width="1.3"/><line x1="202" y1="55" x2="205" y2="55" stroke="#111" stroke-width="1.3"/>'
        + '<path d="M158 148 V52" stroke="#00b894" stroke-width="3" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M214 82 H152 Q122 82 122 114 V162" stroke="#f39c12" stroke-width="3" fill="none" marker-end="url(#ah-y)"/>'
        + _car(158, 166, 0, "#008f7b", "A")
        + _car(230, 82, -90, "#d89a26", "B"),
        280, 200
    )

    svgs["prio-oppose-left"] = _wrap(
        _arrow_defs() + _road_cross()
        + '<path d="M158 148 V108 Q158 84 134 84 H66" stroke="#00b894" stroke-width="3.2" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M122 52 V154" stroke="#f39c12" stroke-width="3.2" fill="none" marker-end="url(#ah-y)"/>'
        + _car(158, 166, 0, "#008f7b", "A")
        + _car(122, 34, 180, "#d89a26", "B")
        + '<text x="10" y="188" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#102d38">A left · B straight</text>',
        280, 200
    )

    svgs["prio-both-left"] = _wrap(
        _arrow_defs() + _road_cross()
        # Non-intersecting curves passing IN FRONT of each other (right-side to right-side, Art. 124)
        + '<path d="M158 148 Q134 118 64 82" stroke="#00b894" stroke-width="3.2" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M122 52 Q146 82 216 118" stroke="#f39c12" stroke-width="3.2" fill="none" marker-end="url(#ah-y)"/>'
        + _car(158, 166, 0, "#008f7b", "A")
        + _car(122, 34, 180, "#d89a26", "B")
        + '<text x="10" y="188" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#102d38">Both turn left</text>',
        280, 200
    )

    svgs["prio-roundabout-unsigned"] = _wrap(
        _arrow_defs()
        + '<rect width="280" height="200" rx="10" fill="#dbe8df"/>'
        + '<rect x="116" y="0" width="48" height="200" fill="#45555e"/>'
        + '<rect x="0" y="76" width="280" height="48" fill="#45555e"/>'
        + '<circle cx="140" cy="100" r="64" fill="#45555e"/>'
        + '<circle cx="140" cy="100" r="30" fill="#6aa876" stroke="#fff" stroke-width="2.5"/>'
        + '<path d="M180 124 A47 47 0 0 0 180 76" fill="none" stroke="#00b894" stroke-width="3.2" marker-end="url(#ah-g)"/>'
        + '<path d="M236 88 H192" fill="none" stroke="#f39c12" stroke-width="3.2" marker-end="url(#ah-y)"/>'
        + _car(168, 136, -50, "#008f7b", "A")
        + _car(248, 88, -90, "#d89a26", "B")
        + '<rect x="6" y="6" width="104" height="20" rx="5" fill="#fff" opacity=".92"/>'
        + '<text x="58" y="19.5" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="9.2" fill="#d94841">No B,1 at entry!</text>',
        280, 200
    )

    svgs["prio-roundabout-b1"] = _wrap(
        _arrow_defs()
        + '<rect width="280" height="200" rx="10" fill="#dbe8df"/>'
        + '<rect x="116" y="0" width="48" height="200" fill="#45555e"/>'
        + '<rect x="0" y="76" width="280" height="48" fill="#45555e"/>'
        + '<circle cx="140" cy="100" r="64" fill="#45555e"/>'
        + '<circle cx="140" cy="100" r="30" fill="#6aa876" stroke="#fff" stroke-width="2.5"/>'
        # D,3 in island + B,1 at right entry
        + '<circle cx="140" cy="100" r="14" fill="#0d5ca6"/><path d="M134 94 A9 9 0 1 0 148 102" fill="none" stroke="#fff" stroke-width="2.5"/>'
        + _b1(212, 62)
        + '<path d="M180 124 A47 47 0 0 0 180 76" fill="none" stroke="#00b894" stroke-width="3.2" marker-end="url(#ah-g)"/>'
        + '<path d="M236 88 H196" fill="none" stroke="#f39c12" stroke-width="3.2" marker-end="url(#ah-y)"/>'
        + _car(168, 136, -50, "#008f7b", "A")
        + _car(248, 88, -90, "#d89a26", "B")
        + '<rect x="6" y="6" width="104" height="20" rx="5" fill="#fff" opacity=".92"/>'
        + '<text x="58" y="19.5" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="9.2" fill="#008f7b">B,1 Give Way</text>',
        280, 200
    )

    svgs["prio-driveway"] = _wrap(
        _arrow_defs()
        + '<rect width="280" height="200" rx="10" fill="#dbe8df"/>'
        + '<rect x="92" y="0" width="76" height="200" fill="#45555e"/>'
        + '<line x1="130" y1="0" x2="130" y2="200" stroke="#fff" stroke-width="2" stroke-dasharray="8 6"/>'
        # continuous footway/cycle path along right edge
        + '<rect x="168" y="0" width="22" height="200" fill="#c97b63"/>'
        + '<rect x="190" y="76" width="90" height="48" fill="#a89f91"/>'
        + '<text x="234" y="68" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="8.6" fill="#5c5346">Private driveway</text>'
        + '<path d="M148 148 V48" stroke="#00b894" stroke-width="3.2" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M214 100 H158" stroke="#f39c12" stroke-width="3.2" fill="none" marker-end="url(#ah-y)"/>'
        + _car(148, 166, 0, "#008f7b", "A")
        + _car(234, 100, -90, "#d89a26", "B"),
        280, 200
    )

    svgs["prio-tram"] = _wrap(
        _arrow_defs() + _road_cross()
        # tram tracks along horizontal road
        + '<line x1="0" y1="93" x2="280" y2="93" stroke="#cbd5e1" stroke-width="2"/>'
        + '<line x1="0" y1="107" x2="280" y2="107" stroke="#cbd5e1" stroke-width="2"/>'
        # Tram T coming from left
        + '<rect x="14" y="86" width="76" height="28" rx="6" fill="#00a3e0" stroke="#0b222c" stroke-width="2"/>'
        + '<text x="52" y="104" text-anchor="middle" font-family="Arial,sans-serif" font-weight="900" font-size="11" fill="#fff">TRAM</text>'
        + '<path d="M94 100 H200" stroke="#3498db" stroke-width="3.2" fill="none" marker-end="url(#ah-b)"/>'
        + '<path d="M158 148 V52" stroke="#00b894" stroke-width="3.2" fill="none" marker-end="url(#ah-g)"/>'
        + _car(158, 166, 0, "#008f7b", "A")
        + '<text x="10" y="188" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#102d38">A right · Tram left</text>',
        280, 200
    )

    svgs["prio-narrow-b5"] = _wrap(
        _arrow_defs()
        + '<rect width="280" height="200" rx="10" fill="#dbe8df"/>'
        + '<path d="M96,0 H184 V55 L164,74 V126 L184,145 V200 H96 V145 L116,126 V74 L96,55 Z" fill="#45555e"/>'
        # B,5 facing A (red circle: left black arrow down, right red arrow up)
        + '<circle cx="204" cy="156" r="14" fill="#fff" stroke="#d94841" stroke-width="4"/>'
        + '<path d="M199 148 V162 M195.5 158.5 L199 163 L202.5 158.5" fill="none" stroke="#111" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M209 164 V150 M205.5 153.5 L209 149 L212.5 153.5" fill="none" stroke="#d94841" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        # B,6 facing B (blue square: left red arrow down, right white arrow up)
        + '<rect x="64" y="30" width="24" height="24" rx="4" fill="#0d5ca6"/>'
        + '<path d="M71 35 V48 M68 44.5 L71 49 L74 44.5" fill="none" stroke="#ff5252" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M81 49 V36 M78 39.5 L81 35 L84 39.5" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M154 148 V112" stroke="#00b894" stroke-width="3" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M126 52 V106" stroke="#f39c12" stroke-width="3" fill="none" marker-end="url(#ah-y)"/>'
        + _car(154, 168, 0, "#008f7b", "A")
        + _car(126, 32, 180, "#d89a26", "B")
        + '<text x="204" y="184" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#d94841">B,5</text>'
        + '<text x="76" y="66" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#0d5ca6">B,6</text>',
        280, 200
    )

    svgs["prio-three-cars"] = _wrap(
        _arrow_defs() + _road_cross()
        + '<path d="M158 148 V56" stroke="#00b894" stroke-width="3" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M214 82 H96" stroke="#f39c12" stroke-width="3" fill="none" marker-end="url(#ah-y)"/>'
        + '<path d="M122 52 V146" stroke="#3498db" stroke-width="3" fill="none" marker-end="url(#ah-b)"/>'
        + _car(158, 166, 0, "#008f7b", "A")
        + _car(230, 82, -90, "#d89a26", "B")
        + _car(122, 34, 180, "#1784b5", "C")
        + '<text x="10" y="188" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#102d38">3 cars (A, B, C)</text>',
        280, 200
    )

    svgs["prio-stop-vs-yield"] = _wrap(
        _arrow_defs() + _road_cross()
        + _b2(188, 152) + _b1(92, 48)
        + '<path d="M158 148 V106 Q158 84 134 84 H74" stroke="#00b894" stroke-width="3" fill="none" marker-end="url(#ah-g)"/>'
        + '<path d="M122 52 V148" stroke="#f39c12" stroke-width="3" fill="none" marker-end="url(#ah-y)"/>'
        + _car(158, 166, 0, "#008f7b", "A")
        + _car(122, 34, 180, "#d89a26", "B")
        + '<text x="10" y="188" font-family="Arial,sans-serif" font-weight="800" font-size="9.5" fill="#102d38">A: STOP · B: B,1</text>',
        280, 200
    )

    # === 5. EMERGENCY CORRIDORS (LESSON 4 + QUIZ) ===
    svgs["corridor-2lane"] = _wrap(
        '<rect width="260" height="160" rx="10" fill="#3a4a54"/>'
        # shoulder right
        '<rect x="210" y="0" width="38" height="160" fill="#52646f"/>'
        '<line x1="210" y1="0" x2="210" y2="160" stroke="#fff" stroke-width="3"/>'
        '<line x1="12" y1="0" x2="12" y2="160" stroke="#fff" stroke-width="3"/>'
        '<line x1="111" y1="0" x2="111" y2="160" stroke="#fff" stroke-width="2" stroke-dasharray="10 8"/>'
        # green corridor band
        '<rect x="82" y="0" width="58" height="160" fill="#008f7b" opacity=".28"/>'
        + _car(42, 42, 0, "#94a3b8", "L") + _car(42, 114, 0, "#94a3b8", "L")
        + _car(182, 42, 0, "#94a3b8", "R") + _car(182, 114, 0, "#94a3b8", "R")
        + _car(111, 92, 0, "#d94841", "112")
        + '<text class="svg-quiz-hide" x="111" y="22" text-anchor="middle" font-family="Arial,sans-serif" font-weight="900" font-size="11" fill="#85dac5">CORRIDOR</text>',
        260, 160
    )

    svgs["corridor-3lane"] = _wrap(
        '<rect width="280" height="160" rx="10" fill="#3a4a54"/>'
        '<rect x="236" y="0" width="34" height="160" fill="#52646f"/>'
        '<line x1="10" y1="0" x2="10" y2="160" stroke="#fff" stroke-width="3"/>'
        '<line x1="86" y1="0" x2="86" y2="160" stroke="#fff" stroke-width="2" stroke-dasharray="10 8"/>'
        '<line x1="160" y1="0" x2="160" y2="160" stroke="#fff" stroke-width="2" stroke-dasharray="10 8"/>'
        '<line x1="236" y1="0" x2="236" y2="160" stroke="#fff" stroke-width="3"/>'
        # corridor between lane 1 and lane 2
        '<rect x="64" y="0" width="54" height="160" fill="#008f7b" opacity=".28"/>'
        + _car(34, 42, 0, "#94a3b8", "1") + _car(34, 114, 0, "#94a3b8", "1")
        + _car(142, 42, 0, "#94a3b8", "2") + _car(142, 114, 0, "#94a3b8", "2")
        + _car(222, 42, 0, "#94a3b8", "3") + _car(222, 114, 0, "#94a3b8", "3")
        + _car(91, 92, 0, "#d94841", "112")
        + '<text class="svg-quiz-hide" x="91" y="22" text-anchor="middle" font-family="Arial,sans-serif" font-weight="900" font-size="10.5" fill="#85dac5">CORRIDOR</text>',
        280, 160
    )

    # === 5B. TURNING POSITIONING (ART. 122, LESSON 4) ===
    svgs["turn-position"] = _wrap(
        _arrow_defs()
        + '<rect width="280" height="170" rx="10" fill="#dbe8df"/>'
        # Left panel: Two-way road (right tight, left from centre axis)
        + '<rect x="10" y="10" width="124" height="150" rx="8" fill="#45555e"/>'
        + '<line x1="72" y1="62" x2="72" y2="160" stroke="#fff" stroke-width="2" stroke-dasharray="6 5"/>'
        + '<rect x="10" y="10" width="124" height="52" rx="6" fill="#45555e"/>'
        + '<line x1="10" y1="36" x2="134" y2="36" stroke="#fff" stroke-width="1.5" stroke-dasharray="5 5"/>'
        # Right turn tight
        + '<path d="M116 140 V64 Q116 48 128 48" fill="none" stroke="#00b894" stroke-width="3" marker-end="url(#ah-g)"/>'
        # Left turn from centre axis wide into right lane
        + '<path d="M84 140 V62 Q84 24 24 24" fill="none" stroke="#f39c12" stroke-width="3" marker-end="url(#ah-y)"/>'
        + '<text class="svg-quiz-hide" x="72" y="153" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="8.5" fill="#fff">Two-way: R tight · L axis</text>'
        # Right panel: One-way street (left turn from far left edge!)
        + '<rect x="146" y="10" width="124" height="150" rx="8" fill="#45555e"/>'
        + '<rect x="146" y="10" width="124" height="52" rx="6" fill="#45555e"/>'
        + '<line x1="146" y1="36" x2="270" y2="36" stroke="#fff" stroke-width="1.5" stroke-dasharray="5 5"/>'
        + '<path d="M250 140 V64 Q250 48 264 48" fill="none" stroke="#00b894" stroke-width="3" marker-end="url(#ah-g)"/>'
        + '<path d="M168 140 V54 Q168 24 152 24" fill="none" stroke="#f39c12" stroke-width="3" marker-end="url(#ah-y)"/>'
        + '<path d="M208 138 V100 M202 108 L208 98 L214 108" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round"/>'
        + '<text class="svg-quiz-hide" x="208" y="153" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="8.5" fill="#fde047">One-way: L from left edge</text>',
        280, 170
    )

    svgs["roundabout-multilane"] = _wrap(
        _arrow_defs()
        + '<rect width="280" height="210" rx="10" fill="#dbe8df"/>'
        # 4 approaches
        + '<rect x="108" y="0" width="64" height="210" fill="#45555e"/>'
        + '<rect x="0" y="73" width="280" height="64" fill="#45555e"/>'
        # 2-lane circular carriageway
        + '<circle cx="140" cy="105" r="72" fill="#45555e"/>'
        + '<circle cx="140" cy="105" r="52" fill="none" stroke="#fff" stroke-width="1.8" stroke-dasharray="6 5"/>'
        + '<circle cx="140" cy="105" r="30" fill="#6aa876" stroke="#fff" stroke-width="2.5"/>'
        # Approach lane dividers
        + '<line x1="140" y1="176" x2="140" y2="210" stroke="#fff" stroke-width="2"/>'
        + '<line x1="156" y1="176" x2="156" y2="210" stroke="#fff" stroke-width="1.5" stroke-dasharray="5 4"/>'
        # Outer lane green path (Exit 1 right & Exit 2 straight)
        + '<path d="M164 202 V168 Q168 134 214 121" fill="none" stroke="#00b894" stroke-width="3" marker-end="url(#ah-g)"/>'
        + '<path d="M164 178 Q196 146 198 105 Q198 62 156 36 V14" fill="none" stroke="#00b894" stroke-width="2.6" stroke-dasharray="5 3" marker-end="url(#ah-g)"/>'
        # Inner lane amber path (Exit 3 left: enter inner -> shift outer -> exit)
        + '<path d="M148 202 V160 A41 41 0 0 0 140 64 A54 54 0 0 0 80 88 H16" fill="none" stroke="#f39c12" stroke-width="3" marker-end="url(#ah-y)"/>'
        # Labels
        + '<text x="140" y="108" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="9" fill="#fff">2-LANE</text>'
        + '<rect x="6" y="6" width="114" height="20" rx="5" fill="#fff" opacity=".92"/>'
        + '<text x="63" y="19" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="8.8" fill="#008f7b">Outer: R / Straight</text>'
        + '<rect x="160" y="6" width="114" height="20" rx="5" fill="#fff" opacity=".92"/>'
        + '<text x="217" y="19" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="8.8" fill="#b47b11">Inner: Left / U-turn</text>',
        280, 210
    )

    # === 6. DASHBOARD WARNING LIGHTS (LESSON 8 + QUIZ) ===
    def _dash(color, path_html):
        return _wrap(
            f'<rect width="120" height="90" rx="12" fill="#101c22"/>'
            f'<g stroke="{color}" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{path_html}</g>',
            120, 90
        )

    svgs["dash-oil"] = _dash("#ff5252", '<path d="M24 54 L40 42 H74 L94 34 L86 58 H38 Z"/><path d="M48 42 V32 M40 32 H56"/><path d="M96 48 C100 54 100 62 96 64 C92 62 92 54 96 48 Z" fill="#ff5252"/>')
    svgs["dash-brake"] = _dash("#ff5252", '<circle cx="60" cy="45" r="20"/><path d="M32 30 A28 28 0 0 0 32 60 M88 30 A28 28 0 0 1 88 60"/><line x1="60" y1="33" x2="60" y2="49"/><circle cx="60" cy="57" r="2" fill="#ff5252"/>')
    svgs["dash-temp"] = _dash("#ff5252", '<line x1="60" y1="20" x2="60" y2="54"/><circle cx="60" cy="58" r="6" fill="#ff5252"/><path d="M60 28 H70 M60 36 H70 M60 44 H70"/><path d="M30 68 Q40 62 50 68 T70 68 T90 68"/>')
    svgs["dash-battery"] = _dash("#ff5252", '<rect x="30" y="30" width="60" height="38" rx="4"/><line x1="40" y1="24" x2="48" y2="24"/><line x1="72" y1="24" x2="80" y2="24"/><line x1="39" y1="49" x2="49" y2="49"/><line x1="71" y1="49" x2="81" y2="49"/><line x1="76" y1="44" x2="76" y2="54"/>')
    svgs["dash-engine"] = _dash("#f3bc5f", '<path d="M34 38 H46 L52 30 H72 L78 38 H88 V58 H78 L72 64 H44 L34 56 Z"/><line x1="50" y1="24" x2="70" y2="24"/><line x1="26" y1="42" x2="26" y2="54"/>')
    svgs["dash-abs"] = _dash("#f3bc5f", '<circle cx="60" cy="45" r="21"/><path d="M31 30 A29 29 0 0 0 31 60 M89 30 A29 29 0 0 1 89 60"/><text x="60" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-weight="900" font-size="14" stroke="none" fill="#f3bc5f">ABS</text>')
    svgs["dash-esc"] = _dash("#f3bc5f", '<path d="M40 38 L46 24 H74 L80 38 V48 H40 Z"/><path d="M44 54 Q52 62 44 70 M76 54 Q68 62 76 70"/>')
    svgs["dash-tpms"] = _dash("#f3bc5f", '<path d="M42 26 A22 22 0 1 0 78 26 L74 62 H46 Z"/><line x1="60" y1="34" x2="60" y2="48"/><circle cx="60" cy="56" r="2" fill="#f3bc5f"/>')
    svgs["dash-fog-rear"] = _dash("#f3bc5f", '<path d="M34 30 H52 A16 16 0 0 1 52 60 H34 Z"/><path d="M64 34 H88 M64 45 H88 M64 56 H88"/><path d="M74 28 Q70 36 76 45 T74 62"/>')
    svgs["dash-highbeam"] = _dash("#4da6ff", '<path d="M62 28 A17 17 0 0 1 62 62 H54 V28 Z"/><line x1="30" y1="33" x2="48" y2="33"/><line x1="30" y1="45" x2="48" y2="45"/><line x1="30" y1="57" x2="48" y2="57"/>')

    # Make all SVG marker IDs unique per diagram so DOM has zero duplicate IDs
    for key, markup in list(svgs.items()):
        if 'id="ah-' in markup:
            svgs[key] = markup.replace('id="ah-', f'id="{key}-ah-').replace('url(#ah-', f'url(#{key}-ah-')

    return svgs


if __name__ == "__main__":
    lib = build_svg_library()
    print(f"Built {len(lib)} SVGs, total {sum(len(v) for v in lib.values())} bytes")
