import streamlit as st
st.set_page_config(page_title="Chemical Reaction", page_icon="🧪", layout="wide")
if "selected_class" not in st.session_state: st.session_state.selected_class = None
if "current_exp" not in st.session_state: st.session_state.current_exp = None
if "score" not in st.session_state: st.session_state.score = 0
if "solved" not in st.session_state: st.session_state.solved = set()
if "container" not in st.session_state: st.session_state.container = None
if "poured" not in st.session_state: st.session_state.poured = []
if "pouring" not in st.session_state: st.session_state.pouring = None
if "page" not in st.session_state: st.session_state.page = "practical"
if "viva_done" not in st.session_state: st.session_state.viva_done = set()
if "viva_score" not in st.session_state: st.session_state.viva_score = 0
MAX_POUR = 3

def test_tube(liquid_color, liquid_height=0, bubbles=0, flame=None, label="", status="", props_text="", anim="none", pouring_chem=""):
    css = "<style>@keyframes rise{0%{bottom:5px;opacity:0}20%{opacity:1}100%{bottom:110px;opacity:0}} @keyframes fall{0%{top:5px;opacity:1}100%{top:95px;opacity:1}} @keyframes shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-4px)}75%{transform:translateX(4px)}} @keyframes flicker{0%,100%{transform:translateX(-50%) scale(1)}50%{transform:translateX(-50%) scale(1.15)}} @keyframes pour{0%{transform:translateY(-20px) rotate(-20deg);opacity:0}30%{opacity:1}100%{transform:translateY(10px) rotate(-60deg);opacity:1}} .bub{position:absolute;width:10px;height:10px;background:#fff;border:1px solid #333;border-radius:50%;animation:rise 2s infinite} .ppt{position:absolute;width:12px;height:12px;border-radius:50%;animation:fall 2.5s infinite} .shake{animation:shake 0.4s infinite} .flame{animation:flicker 0.5s infinite} .pourbottle{animation:pour 1.2s ease-in-out; font-size:55px;}</style>"
    bubbles_h = ""
    for i in range(bubbles):
        bubbles_h += f'<div class="bub" style="left:{12+i*18}px; animation-delay:{i*0.4}s;"></div>'
    ppt_h = ""
    if anim == "ppt":
        for i in range(8):
            ppt_h += f'<div class="ppt" style="left:{8+i*12}px; background:{liquid_color}; animation-delay:{i*0.3}s;"></div>'
    if anim == "gas":
        bubbles_h = ""
        for i in range(10):
            bubbles_h += f'<div class="bub" style="left:{5+i*10}px; animation-delay:{i*0.2}s; width:7px; height:7px;"></div>'
    flame_h = ""
    if flame:
        flame_h = f'<div class="flame" style="position:absolute; bottom:12px; left:50%; transform:translateX(-50%); font-size:42px;">{flame}</div>'
    pour_h = ""
    if pouring_chem:
        pour_h = f'<div style="text-align:center;"><div class="pourbottle">🧪</div><div style="color:#29b6f6; font-size:26px;">💧💧💧</div></div>'
    shake_class = " shake" if anim == "mixed" else ""
    html = css + pour_h + '<div style="display:flex; justify-content:center; background:#0a0a0a; border-radius:20px; padding:15px; height:310px; border:3px solid #333;">'
    html += f'<div class="{shake_class}" style="width:110px; height:240px; border:4px solid #fff; border-radius:0 0 55px 55px; background:rgba(255,255,255,0.05); position:relative; overflow:hidden; margin-top:15px;">'
    if liquid_height > 0:
        html += f'<div style="position:absolute; bottom:0; width:100%; height:{liquid_height}%; background:{liquid_color}; border-top:2px solid #000; border-radius:0 0 50px 50px;">{bubbles_h}{ppt_h}</div>{flame_h}</div></div>'
    else:
        html += f'<div style="position:absolute; bottom:0; width:100%; height:0%;"></div>{flame_h}</div></div>'
    html += f'<div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>{status}</b></div>'
    html += f'<center><b>{label}</b><br><small>{props_text}</small></center>'
    return html

def conical_flask(liquid_color, liquid_height=0, bubbles=0, flame=None, label="", status="", props_text="", anim="none", pouring_chem=""):
    # === NEW: REALISTIC GLASS CONICAL FLASK - SAME AS YOUR IMAGE ===
    # Body: neck 80-120, body triangle 10,240 to 190,240 to 120,55 to 80,55
    # Liquid height is % of body height (55 to 240 = 185px)
    liquid_top_y = 240 - (liquid_height / 100 * 185) if liquid_height > 0 else 240
    # Bubbles inside liquid - positioned in bottom area
    bubbles_svg = ""
    if liquid_height > 0:
        n = bubbles if bubbles > 0 else (8 if anim in ["gas","ppt"] else 4)
        if anim == "gas":
            n = 12
        for i in range(n):
            bx = 45 + (i * 12) % 110
            by = 210 - (i * 11) % int(max(20, liquid_height*1.4))
            r = 3 + (i % 3)
            bubbles_svg += f'<circle cx="{bx}" cy="{by}" r="{r}" fill="white" opacity="0.7"><animate attributeName="cy" values="{by};{max(70, liquid_top_y+5)};{by}" dur="1.8s" begin="{i*0.2}s" repeatCount="indefinite"/></circle>'
    # Precipitate dots falling
    ppt_svg = ""
    if anim == "ppt" and liquid_height > 0:
        for i in range(10):
            px = 40 + i*12
            ppt_svg += f'<circle cx="{px}" cy="100" r="5" fill="{liquid_color}" stroke="white" stroke-width="0.5"><animate attributeName="cy" values="80;220;80" dur="2.2s" begin="{i*0.3}s" repeatCount="indefinite"/></circle>'
    flame_h = f'<div style="position:absolute; bottom:5px; left:50%; transform:translateX(-50%); font-size:42px;">{flame}</div>' if flame else ""
    pour_h = f'<div style="text-align:center;"><div class="pourbottle">🧪</div><div style="color:#29b6f6; font-size:26px;">💧💧💧</div></div>' if pouring_chem else ""
    shake_class = " shake" if anim == "mixed" else ""
    # Dark realistic liquid gradient - darker at bottom like your image
    html = pour_h + '<div style="display:flex; justify-content:center; background:#0a0a0a; border-radius:20px; padding:15px; height:310px; border:3px solid #333;">'
    html += f'<div class="{shake_class}" style="position:relative; margin-top:5px;">'
    html += f'''<svg width="210" height="270" viewBox="0 0 200 270">
      <defs>
        <clipPath id="flaskClip"><polygon points="80,55 120,55 190,240 10,240"/></clipPath>
        <linearGradient id="liqGrad" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stop-color="{liquid_color}" stop-opacity="0.92"/>
          <stop offset="55%" stop-color="{liquid_color}" stop-opacity="1"/>
          <stop offset="100%" stop-color="#0a0a1a" stop-opacity="1"/>
        </linearGradient>
        <linearGradient id="glassGrad" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="white" stop-opacity="0.55"/>
          <stop offset="18%" stop-color="white" stop-opacity="0.08"/>
          <stop offset="50%" stop-color="white" stop-opacity="0"/>
          <stop offset="85%" stop-color="white" stop-opacity="0.18"/>
          <stop offset="100%" stop-color="white" stop-opacity="0.45"/>
        </linearGradient>
      </defs>
      <!-- Neck -->
      <rect x="80" y="12" width="40" height="45" fill="rgba(255,255,255,0.08)" stroke="white" stroke-width="3"/>
      <rect x="80" y="12" width="40" height="45" fill="url(#glassGrad)"/>
      <rect x="80" y="12" width="40" height="8" fill="white" opacity="0.9"/>
      <!-- Body Glass -->
      <polygon points="80,55 120,55 190,240 10,240" fill="rgba(255,255,255,0.06)" stroke="white" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Liquid - clipped to flask shape, dark & real -->
      <g clip-path="url(#flaskClip)">
        <rect x="0" y="{liquid_top_y}" width="200" height="240" fill="url(#liqGrad)"/>
        <rect x="0" y="{liquid_top_y}" width="200" height="4" fill="white" opacity="0.35"/>
        {bubbles_svg}
        {ppt_svg}
        <!-- Dark swirl / texture like real reaction -->
        <ellipse cx="100" cy="190" rx="65" ry="18" fill="black" opacity="0.25"/>
        <ellipse cx="70" cy="220" rx="40" ry="10" fill="black" opacity="0.22"/>
      </g>
      <!-- Glass shine - left highlight like your image -->
      <polygon points="80,55 95,55 45,240 25,240" fill="white" opacity="0.22"/>
      <polygon points="120,55 135,55 175,240 155,240" fill="white" opacity="0.14"/>
      <polygon points="80,55 120,55 190,240 10,240" fill="none" stroke="white" stroke-width="3.5" stroke-linejoin="round"/>
      <!-- Bottom base line -->
      <line x1="10" y1="240" x2="190" y2="240" stroke="white" stroke-width="4"/>
    </svg>'''
    html += flame_h + '</div></div>'
    html += f'<div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>{status}</b></div>'
    html += f'<center><b>{label}</b><br><small>{props_text}</small></center>'
    return html

def proper_beaker(liquid_color, liquid_height=0, bubbles=0, flame=None, label="", status="", props_text="", anim="none", pouring_chem=""):
    bubbles_h = ""
    for i in range(bubbles):
        bubbles_h += f'<div class="bub" style="left:{15+i*18}px; animation-delay:{i*0.4}s;"></div>'
    if anim == "gas":
        bubbles_h = "".join([f'<div class="bub" style="left:{10+i*12}px; animation-delay:{i*0.2}s; width:7px; height:7px;"></div>' for i in range(10)])
    flame_h = f'<div style="position:absolute; bottom:12px; left:50%; transform:translateX(-50%); font-size:42px;">{flame}</div>' if flame else ""
    pour_h = f'<div style="text-align:center;"><div class="pourbottle">🧪</div><div style="color:#29b6f6; font-size:26px;">💧💧💧</div></div>' if pouring_chem else ""
    shake_class = " shake" if anim == "mixed" else ""
    html = pour_h + '<div style="display:flex; justify-content:center; background:#0a0a0a; border-radius:20px; padding:15px; height:310px; border:3px solid #333;">'
    html += f'<div class="{shake_class}" style="width:150px; height:230px; border:4px solid #fff; border-top:none; border-radius:0 0 12px 12px; background:rgba(255,255,255,0.05); position:relative; overflow:hidden; margin-top:15px;">'
    html += '<div style="position:absolute; right:6px; top:15px; color:#bbb; font-size:11px; line-height:28px; text-align:right; z-index:2;">100<br>75<br>50<br>25</div>'
    html += '<div style="position:absolute; right:-10px; top:0; width:14px; height:22px; border:3px solid #fff; border-left:none; border-radius:0 10px 10px 0;"></div>'
    if liquid_height > 0:
        html += f'<div style="position:absolute; bottom:0; width:100%; height:{liquid_height}%; background:{liquid_color}; border-top:2px solid #000;">{bubbles_h}</div>{flame_h}'
    html += '</div></div>'
    html += f'<div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>{status}</b></div>'
    html += f'<center><b>{label}</b><br><small>{props_text}</small></center>'
    return html

def glassware_preview():
    # EXACT STYLE YOU WANT: thick white outline, black inside, empty, no shading
    # Conical Flask preview now uses SAME realistic glass style as your image
    return """<div style="display:flex; justify-content:center; gap:40px; background:#0a0a0a; border-radius:20px; padding:20px 10px 10px 10px; border:3px solid #333; align-items:flex-start;">
    <div style="text-align:center; flex:1;">
        <svg width="130" height="230" viewBox="0 0 130 230">
            <path d="M20 10 L110 10 L110 165 Q110 220 65 220 Q20 220 20 165 Z" fill="black" stroke="white" stroke-width="6" stroke-linejoin="round"/>
        </svg><div style="color:white; font-weight:bold; margin-top:5px;">Test Tube</div>
    </div>
    <div style="text-align:center; flex:1;">
        <svg width="170" height="230" viewBox="0 0 200 270">
            <defs><linearGradient id="pgGlass" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="white" stop-opacity="0.5"/><stop offset="20%" stop-color="white" stop-opacity="0.08"/><stop offset="85%" stop-color="white" stop-opacity="0.15"/><stop offset="100%" stop-color="white" stop-opacity="0.4"/></linearGradient></defs>
            <rect x="80" y="12" width="40" height="45" fill="rgba(255,255,255,0.08)" stroke="white" stroke-width="3"/>
            <polygon points="80,55 120,55 190,240 10,240" fill="black" stroke="white" stroke-width="4" stroke-linejoin="round"/>
            <polygon points="80,55 95,55 45,240 25,240" fill="white" opacity="0.22"/>
            <polygon points="120,55 135,55 175,240 155,240" fill="white" opacity="0.14"/>
            <polygon points="80,55 120,55 190,240 10,240" fill="none" stroke="white" stroke-width="3.5" stroke-linejoin="round"/>
        </svg><div style="color:white; font-weight:bold; margin-top:5px;">Conical Flask</div>
    </div>
    <div style="text-align:center; flex:1;">
        <svg width="160" height="230" viewBox="0 0 160 230">
            <path d="M20 25 L130 25 L155 35 L155 50 L140 50 L140 195 Q140 220 115 220 L45 220 Q20 220 20 195 Z" fill="black" stroke="white" stroke-width="6" stroke-linejoin="round"/>
            <line x1="125" y1="70" x2="140" y2="70" stroke="white" stroke-width="4"/><line x1="125" y1="90" x2="140" y2="90" stroke="white" stroke-width="4"/><line x1="125" y1="110" x2="140" y2="110" stroke="white" stroke-width="4"/><line x1="125" y1="130" x2="140" y2="130" stroke="white" stroke-width="4"/><line x1="125" y1="150" x2="140" y2="150" stroke="white" stroke-width="4"/><line x1="125" y1="170" x2="140" y2="170" stroke="white" stroke-width="4"/>
        </svg><div style="color:white; font-weight:bold; margin-top:5px;">Beaker</div>
    </div>
    </div><div style="text-align:center; color:white; background:#102a3a; padding:8px; border-radius:10px; margin-top:8px;"><b>Pick Lab Equipment</b></div>"""

def get_viva(exp):
    eid, title, typ, correct_color, correct_status, correct_prop, sample_prop, q, opts, correct, expl, wrong_map = exp
    wrong1 = list(wrong_map.keys())[0] if wrong_map else "Water"
    return [
        (f"Q1. In {title}, what do you observe after adding {correct_prop} to {sample_prop}?", [correct_status, "No change", "Black colour", "Solution becomes colourless"], correct_status, expl),
        (f"Q2. What is the correct reagent to test {sample_prop} in this experiment?", [correct_prop, wrong1, "Distilled Water", "Common Salt"], correct_prop, f"Correct reagent for {sample_prop} is {correct_prop}. {expl}"),
        (f"Q3. {q}", opts, correct, expl),
        (f"Q4. If you add {wrong1} instead of {correct_prop} to {sample_prop}, what happens?", [list(wrong_map[wrong1])[1] if wrong1 in wrong_map else "No reaction", correct_status, "Same observation as correct reagent", "Explosion"], list(wrong_map[wrong1])[1] if wrong1 in wrong_map else "No reaction", f"{wrong1} does NOT give correct result. {expl}"),
        (f"Q5. Why do we do this experiment - {title}?", [f"To confirm / identify {sample_prop}", "To make soap", "To clean test tube", "To heat water"], f"To confirm / identify {sample_prop}", f"This test confirms presence of {sample_prop}. Observation: {correct_status}. {expl}"),
    ]

EXP_1PUC = [
    ("1", "Salt Analysis - NaCl", "salt", "#29b6f6", "White AgCl PPT Formed!", "🧴 AgNO3", "🧪 NaCl Sample", "After adding AgNO3 to NaCl, what ppt forms?", ["White AgCl ppt", "Yellow ppt", "No ppt", "Black ppt"], "White AgCl ppt", "AgNO3 + Cl- → AgCl White ppt.", {"🧴 BaCl2": ("#e3f2fd", "No PPT - BaCl2 + NaCl = No reaction.", "none"), "🧴 Dil HCl": ("#e3f2fd", "No change - HCl + NaCl = No reaction.", "none"), "🧴 NaOH": ("#e3f2fd", "No PPT - NaOH + NaCl = No reaction.", "none"), "🧴 KI": ("#e3f2fd", "No PPT - KI + NaCl = No reaction.", "none"), "🔥 Bunsen Burner": ("#e3f2fd", "No change on heating.", "gas")}),
    ("2", "Salt Analysis - CuSO4", "salt", "#03a9f4", "White BaSO4 PPT Formed!", "🧴 BaCl2", "🧪 CuSO4 Sample", "CuSO4 + BaCl2 gives?", ["White BaSO4 ppt", "Red ppt", "No change", "Green gas"], "White BaSO4 ppt", "BaCl2 + SO4 → BaSO4 White ppt.", {"🧴 AgNO3": ("#29b6f6", "No PPT - AgNO3 + CuSO4 = No reaction.", "none"), "🧴 NaOH": ("#1565c0", "Blue Cu(OH)2 PPT - CuSO4 + NaOH → Cu(OH)2 Blue ppt.", "ppt"), "🧴 Dil HCl": ("#29b6f6", "No PPT - HCl + CuSO4 = No reaction.", "none"), "🧴 KI": ("#a1887f", "Brownish ppt - CuSO4 + KI → CuI + I2 Brown.", "ppt")}),
    ("3", "Salt Analysis - CaCO3", "salt", "#ffee58", "CO2 Gas - Brisk Effervescence!", "🧴 Dil HCl", "🧪 CaCO3 Sample", "CaCO3 + Dil HCl gives?", ["CO2 - Lime water milky", "H2 pop", "No gas", "Brown gas"], "CO2 - Lime water milky", "CaCO3 + HCl → CO2.", {"🧴 NaOH": ("#f5f5f5", "No gas - NaOH + CaCO3 = No reaction.", "none"), "🧴 AgNO3": ("#f5f5f5", "No gas - AgNO3 + CaCO3 = Slight white ppt, but NO CO2.", "ppt"), "🧴 BaCl2": ("#ffffff", "White BaCO3 ppt - BaCl2 + CaCO3 → BaCO3 White ppt, but NO gas.", "ppt"), "🧴 KI": ("#f5f5f5", "No gas, No ppt - KI + CaCO3 = No reaction.", "none")}),
    ("4", "Salt Analysis - NH4Cl", "salt", "#9e9e9e", "NH3 Pungent Gas Released!", "🧴 NaOH", "🧪 NH4Cl Sample", "NH4Cl + NaOH on heating gives?", ["NH3 pungent gas", "O2", "Cl2", "CO2"], "NH3 pungent gas", "NH4+ + NaOH → NH3.", {"🧴 Dil HCl": ("#eeeeee", "No gas - HCl + NH4Cl = No reaction.", "none"), "🧴 AgNO3": ("#ffffff", "White AgCl PPT - AgNO3 + NH4Cl → AgCl White ppt.", "ppt"), "🧴 BaCl2": ("#eeeeee", "No reaction - BaCl2 + NH4Cl = No ppt, no gas.", "none"), "🧴 KI": ("#eeeeee", "No gas - KI + NH4Cl = No reaction.", "none")}),
    ("5", "Salt Analysis - Na2CO3", "salt", "#ffeb3b", "Brisk CO2 Effervescence!", "🧴 Dil HCl", "🧪 Na2CO3 Sample", "Na2CO3 + Acid gives?", ["Brisk CO2 effervescence", "No reaction", "Yellow ppt", "Pop sound"], "Brisk CO2 effervescence", "CO3 + Acid → CO2.", {"🧴 NaOH": ("#ffffff", "No gas - NaOH + Na2CO3 = No reaction.", "none"), "🧴 AgNO3": ("#fff8e1", "White Ag2CO3 PPT - AgNO3 + Na2CO3 → Ag2CO3 White ppt. NO gas.", "ppt"), "🧴 BaCl2": ("#ffffff", "White BaCO3 PPT - BaCl2 + Na2CO3 → BaCO3 White ppt. NO gas.", "ppt"), "🧴 KI": ("#ffffff", "No gas, No ppt - KI + Na2CO3 = No reaction.", "none")}),
    ("6", "Salt Analysis - KCl", "flame", "#ce93d8", "Lilac Flame - K+ Confirmed!", "🥢 Platinum Wire", "🧪 KCl Sample", "KCl flame test colour?", ["Lilac", "Yellow", "Green", "Red"], "Lilac", "K+ = Lilac.", {"🧴 Conc HCl": ("#263238", "Wire cleaned only - No flame colour yet.", "none"), "🔥 Bunsen Burner": ("#ce93d8", "Lilac Flame - KCl in flame gives Lilac.", "flame"), "👓 Blue Glass": ("#ce93d8", "Lilac through Blue Glass.", "none")}),
    ("7", "Acid-Base - HCl + Blue Litmus", "acid", "#ef9a9a", "Blue Litmus → RED - Acid!", "🧻 Blue Litmus", "🧪 HCl Sample", "HCl (pH 1) + Blue Litmus → ?", ["Blue → Red", "Stays Blue", "Turns Pink", "Turns Green"], "Blue → Red", "Acid turns blue litmus red.", {"🧻 Red Litmus": ("#ef9a9a", "Red Litmus stays RED - No change.", "none"), "🩸 Phenolphthalein": ("#ffffff", "Colorless - Phenolphthalein is colorless in acid.", "none"), "🩸 Methyl Orange": ("#ff7043", "RED - Methyl Orange turns Red in acid.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - No change in acid.", "none"), "📄 pH Paper": ("#ef9a9a", "pH Paper turns RED - pH 1.", "none")}),
    ("8", "Acid-Base - NaOH + Red Litmus", "acid", "#90caf9", "Red Litmus → BLUE - Base!", "🧻 Red Litmus", "🧪 NaOH Sample", "NaOH (pH 13) + Red Litmus → ?", ["Red → Blue", "Stays Red", "Turns Yellow", "No change"], "Red → Blue", "Base turns red litmus blue.", {"🧻 Blue Litmus": ("#90caf9", "Blue Litmus stays BLUE - No change.", "none"), "🩸 Phenolphthalein": ("#f48fb1", "PINK - Phenolphthalein turns Pink in base.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Methyl Orange turns Yellow in base.", "none"), "🟡 Turmeric": ("#b71c1c", "Reddish-Brown - Turmeric turns Reddish-Brown in base.", "none"), "📄 pH Paper": ("#1a237e", "pH Paper turns DARK BLUE - pH 13.", "none")}),
    ("9", "Acid-Base - NaOH + Phenolphthalein", "acid", "#f48fb1", "PINK - Base Confirmed!", "🩸 Phenolphthalein", "🧪 NaOH Sample", "NaOH + Phenolphthalein → ?", ["Pink", "Colorless", "Yellow", "Red"], "Pink", "Phenolphthalein pink in base.", {"🧻 Blue Litmus": ("#90caf9", "Stays BLUE - No pink.", "none"), "🧻 Red Litmus": ("#90caf9", "Red → BLUE - Not Pink.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Not Pink.", "none"), "🟡 Turmeric": ("#b71c1c", "Reddish-Brown - Not Pink.", "none"), "📄 pH Paper": ("#1a237e", "Dark Blue - pH 13, not Pink.", "none")}),
    ("10", "Acid-Base - HCl + Methyl Orange", "acid", "#ff7043", "RED - Acid Confirmed!", "🩸 Methyl Orange", "🧪 HCl Sample", "HCl + Methyl Orange → ?", ["Red", "Yellow", "Pink", "Blue"], "Red", "Methyl Orange red in acid.", {"🩸 Phenolphthalein": ("#ffffff", "Colorless - No colour in acid.", "none"), "🧻 Red Litmus": ("#ef9a9a", "Stays RED - No change.", "none"), "🧻 Blue Litmus": ("#ef9a9a", "Blue → RED - Also proves acid.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - No change.", "none"), "📄 pH Paper": ("#ef9a9a", "pH Paper RED - pH 1.", "none")}),
    ("11", "Acid-Base - Baking Soda + Turmeric", "acid", "#b71c1c", "Reddish Brown - Base!", "🟡 Turmeric", "🧪 Baking Soda Sample", "Baking Soda (Base) + Turmeric → ?", ["Yellow → Reddish Brown", "Stays Yellow", "Turns Blue", "Turns Pink"], "Yellow → Reddish Brown", "Turmeric reddish-brown in base.", {"📄 pH Paper": ("#a5d6a7", "pH Paper turns GREEN - pH ~8.", "none"), "🧻 Red Litmus": ("#90caf9", "Red → BLUE - Not Reddish-Brown.", "none"), "🩸 Phenolphthalein": ("#f48fb1", "Light PINK - Not Reddish-Brown.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Stays Yellow.", "none")}),
    ("12", "Acid-Base - Vinegar pH Test", "acid", "#ff7043", "pH 4 - Weak Acid!", "📄 pH Paper", "🧪 Vinegar Sample", "Vinegar pH is?", ["pH 4 - Weak Acid", "pH 13 - Base", "pH 7 - Neutral", "pH 1 - Strong Acid"], "pH 4 - Weak Acid", "Vinegar weak acid pH ~4.", {"🧻 Blue Litmus": ("#ef9a9a", "Blue → RED - Proves acid, but not pH 4.", "none"), "🧻 Red Litmus": ("#ef9a9a", "Stays RED - No change.", "none"), "🩸 Phenolphthalein": ("#ffffff", "Colorless - No pH value.", "none"), "🩸 Methyl Orange": ("#ff7043", "RED / ORANGE - Not exact pH 4.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - No change.", "none")}),
    ("13", "Flame Test - Sodium", "flame", "#ffeb3b", "Golden Yellow Flame!", "🔥 Bunsen Burner", "🧪 Sodium Sample", "Sodium flame colour?", ["Golden Yellow", "Lilac", "Green", "Brick Red"], "Golden Yellow", "Na+ = Golden Yellow.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#ffeb3b", "Golden Yellow STILL visible through Blue Glass.", "none")}),
    ("14", "Flame Test - Potassium", "flame", "#ce93d8", "Lilac Flame!", "🔥 Bunsen Burner", "🧪 Potassium Sample", "Potassium flame colour?", ["Lilac", "Yellow", "Red", "Green"], "Lilac", "K+ = Lilac.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#ce93d8", "Lilac through Blue Glass.", "none")}),
    ("15", "Flame Test - Calcium", "flame", "#ff8a65", "Brick Red Flame!", "🔥 Bunsen Burner", "🧪 Calcium Sample", "Calcium flame colour?", ["Brick Red", "Apple Green", "Yellow", "Blue"], "Brick Red", "Ca2+ = Brick Red.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#ff8a65", "Brick Red - Appears dull.", "none")}),
    ("16", "Flame Test - Barium", "flame", "#a5d6a7", "Apple Green Flame!", "🔥 Bunsen Burner", "🧪 Barium Sample", "Barium flame colour?", ["Apple Green", "Crimson", "Yellow", "Lilac"], "Apple Green", "Ba2+ = Apple Green.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#a5d6a7", "Green - Bluish-Green.", "none")}),
    ("17", "Flame Test - Strontium", "flame", "#ef5350", "Crimson Red Flame!", "🔥 Bunsen Burner", "🧪 Strontium Sample", "Strontium flame colour?", ["Crimson Red", "Green", "Yellow", "Blue"], "Crimson Red", "Sr2+ = Crimson Red.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#ef5350", "Crimson - Appears dull.", "none")}),
    ("18", "Flame Test - Copper", "flame", "#4dd0e1", "Bluish Green Flame!", "🔥 Bunsen Burner", "🧪 Copper Sample", "Copper flame colour?", ["Bluish Green", "Yellow", "Red", "White"], "Bluish Green", "Cu2+ = Bluish Green.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#4dd0e1", "Bluish-Green.", "none")}),
    ("19", "Gas Test - CO2 Lime Water", "gas", "#e0f2f1", "Milky White - CO2 Confirmed!", "🧴 Lime Water", "🧪 CO2 Gas Sample", "CO2 + Lime water → ?", ["Milky White", "Pink", "No change", "Black"], "Milky White", "Ca(OH)2 + CO2 → CaCO3 milky.", {"🧴 NaOH": ("#ffffff", "No milky - NaOH + CO2 → Na2CO3 soluble, NO milky ppt.", "none"), "🧴 FeSO4": ("#a5d6a7", "Green solution - FeSO4 + CO2 = No reaction.", "none"), "🧴 Conc H2SO4": ("#ffffff", "No milky - Conc H2SO4 does NOT test CO2.", "none"), "🕯️ Glowing Splint": ("#ffffff", "Splint goes OUT - CO2 does NOT support burning.", "none")}),
]
EXP_2PUC = EXP_1PUC + [
    ("20", "Salt Analysis - Pb(NO3)2", "salt", "#ffee58", "Yellow PbI2 - Golden Rain!", "🧴 KI", "🧪 Pb(NO3)2 Sample", "Pb(NO3)2 + KI gives?", ["Yellow PbI2 - Golden Rain", "White ppt", "No ppt", "Black ppt"], "Yellow PbI2 - Golden Rain", "Pb2+ + 2KI → PbI2 Yellow.", {"🧴 AgNO3": ("#ffffff", "White ppt - No Golden Rain.", "ppt"), "🧴 BaCl2": ("#ffffff", "White PbCl2 PPT - White, NOT Yellow Golden Rain.", "ppt"), "🧴 Dil HCl": ("#ffffff", "White PbCl2 PPT - White, NOT Yellow.", "ppt"), "🧴 NaOH": ("#ffffff", "White Pb(OH)2 PPT - White, NOT Yellow.", "ppt")}),
    ("21", "Salt Analysis - FeSO4", "salt", "#a5d6a7", "Green Fe(OH)2 → Brown!", "🧴 NaOH", "🧪 FeSO4 Sample", "FeSO4 + NaOH gives?", ["Green Fe(OH)2 → Brown", "White ppt", "Blue ppt", "No ppt"], "Green Fe(OH)2 → Brown", "Fe2+ green ppt → brown.", {"🧴 BaCl2": ("#ffffff", "White BaSO4 PPT - You proved Sulphate, NOT Iron!", "ppt"), "🧴 AgNO3": ("#ffffff", "White ppt - Slight white, not Green.", "ppt"), "🧴 Dil HCl": ("#a5d6a7", "No ppt - Stays light green.", "none"), "🧴 KI": ("#a5d6a7", "No ppt - Stays green.", "none")}),
    ("22", "Gas Test - Brown Ring Test", "gas", "#8d6e63", "Brown Ring Formed - Nitrate!", "🧴 FeSO4", "🧪 Nitrate Sample", "Brown Ring Test confirms?", ["Nitrate NO3-", "Chloride", "Sulphate", "Carbonate"], "Nitrate NO3-", "NO3- + FeSO4 + H2SO4 → Brown Ring.", {"🧴 Lime Water": ("#ffffff", "No Brown Ring - Lime Water + Nitrate = No reaction.", "none"), "🧴 NaOH": ("#ffffff", "No Brown Ring - No reaction.", "none"), "🧴 Conc H2SO4": ("#ffffff", "No Brown Ring alone - Need FeSO4 + H2SO4 together.", "none"), "🧴 BaCl2": ("#ffffff", "White BaSO4 ppt if Sulphate, but NO Brown Ring.", "ppt")}),
]
st.markdown("<h1 style='text-align:center;'>Chemical Reaction</h1>", unsafe_allow_html=True)
if st.session_state.selected_class is None:
    st.markdown("<h3 style='text-align:center;'>Select Your Class</h3>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("1st PUC - 19 Experiments", use_container_width=True):
            st.session_state.selected_class = "1st PUC"; st.rerun()
    with c2:
        if st.button("2nd PUC - 22 Experiments", use_container_width=True):
            st.session_state.selected_class = "2nd PUC"; st.rerun()
    st.stop()
t1, t2, t3 = st.columns([2,2,1])
t1.markdown(f"**Selected: {st.session_state.selected_class}**")
exps = EXP_1PUC if st.session_state.selected_class == "1st PUC" else EXP_2PUC
t2.markdown(f"Practical Score: {st.session_state.score} / {len(exps)} | Viva Score: {st.session_state.viva_score}")
if t3.button("Change Class"):
    st.session_state.selected_class = None; st.session_state.current_exp = None; st.session_state.container = None; st.session_state.poured = []; st.session_state.pouring = None; st.session_state.page = "practical"; st.rerun()
if st.session_state.current_exp is None:
    st.markdown(f"### {st.session_state.selected_class} - All Experiments - Click One to Play")
    st.progress(len(st.session_state.solved) / len(exps))
    for exp in exps:
        eid = exp[0]; title = exp[1]
        done = "✅" if eid in st.session_state.solved else f"▶️ Exp {eid}"
        viva_done = "✅ Viva" if eid in st.session_state.viva_done else "❓ Viva"
        if st.button(f"{done}  {title}  |  {viva_done}", key=f"list_{eid}", use_container_width=True):
            st.session_state.current_exp = eid; st.session_state.container = None; st.session_state.poured = []; st.session_state.pouring = None; st.session_state.page = "practical"; st.rerun()
    st.stop()
exp = next(e for e in exps if e[0] == st.session_state.current_exp)
eid, title, typ, correct_color, correct_status, correct_prop, sample_prop, q, opts, correct, expl, wrong_map = exp
idx = exps.index(exp)
if st.button("⬅️ Back to All Experiments"):
    st.session_state.current_exp = None; st.session_state.container = None; st.session_state.poured = []; st.session_state.pouring = None; st.rerun()
st.markdown(f"### Experiment {eid} / {len(exps)} - {title}")
st.progress((idx+1)/len(exps))
p1, p2 = st.columns(2)
with p1:
    if st.button("🧪 PAGE 1: Practical Experiment", use_container_width=True, type="primary" if st.session_state.page=="practical" else "secondary"):
        st.session_state.page = "practical"; st.rerun()
with p2:
    if st.button("❓ PAGE 2: Viva - 5 Questions", use_container_width=True, type="primary" if st.session_state.page=="viva" else "secondary"):
        st.session_state.page = "viva"; st.rerun()
if st.session_state.page == "viva":
    st.markdown(f"### ❓ Viva - {title}")
    st.markdown("Answer all 5 viva questions related to this experiment. These are the questions teacher asks in practical exam.")
    viva = get_viva(exp)
    viva_key = f"viva_{eid}"
    if f"{viva_key}_submitted" not in st.session_state:
        st.session_state[f"{viva_key}_submitted"] = False
    for vi, (vq, vopts, vcorrect, vexpl) in enumerate(viva):
        st.markdown(f"**{vq}**")
        st.radio("Select:", vopts, index=None, key=f"{viva_key}_q{vi}", label_visibility="collapsed")
        st.divider()
    if st.button("Submit Viva - Check All 5 Answers", type="primary", use_container_width=True):
        score_v = 0
        for vi, (vq, vopts, vcorrect, vexpl) in enumerate(viva):
            ans = st.session_state.get(f"{viva_key}_q{vi}")
            if ans == vcorrect:
                score_v += 1
                st.success(f"Q{vi+1} ✅ Correct - {vexpl}")
            else:
                st.error(f"Q{vi+1} ❌ Wrong - Correct: {vcorrect} | {vexpl}")
        st.markdown(f"### Your Viva Score: {score_v} / 5")
        if score_v == 5:
            st.balloons()
            st.success("🎉 Perfect Viva! 5/5")
        if eid not in st.session_state.viva_done:
            st.session_state.viva_done.add(eid); st.session_state.viva_score += score_v
    st.divider()
    if st.button("⬅️ Go to Practical Page", use_container_width=True):
        st.session_state.page = "practical"; st.rerun()
    nc1, nc2 = st.columns(2)
    with nc1:
        if idx > 0 and st.button("Previous Experiment", use_container_width=True):
            st.session_state.current_exp = exps[idx-1][0]; st.session_state.container = None; st.session_state.poured = []; st.session_state.pouring = None; st.session_state.page = "practical"; st.rerun()
    with nc2:
        if idx < len(exps)-1 and st.button("Next Experiment", use_container_width=True, type="primary"):
            st.session_state.current_exp = exps[idx+1][0]; st.session_state.container = None; st.session_state.poured = []; st.session_state.pouring = None; st.session_state.page = "practical"; st.rerun()
    st.stop()
if st.session_state.container is None:
    st.markdown("### Step 1: Pick Lab Equipment - Tap One")
    st.markdown(glassware_preview(), unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("🧪 Select Test Tube", use_container_width=True, type="primary"):
            st.session_state.container = "🧪 Test Tube"; st.rerun()
    with c2:
        if st.button("⚗️ Select Conical Flask", use_container_width=True, type="primary"):
            st.session_state.container = "⚗️ Conical Flask"; st.rerun()
    with c3:
        if st.button("🥛 Select Beaker", use_container_width=True, type="primary"):
            st.session_state.container = "🥛 Beaker"; st.rerun()
    st.stop()
if typ == "salt":
    chems = [sample_prop, "🧴 AgNO3", "🧴 BaCl2", "🧴 Dil HCl", "🧴 NaOH", "🧴 KI", "🔥 Bunsen Burner"]
elif typ == "acid":
    chems = [sample_prop, "🧻 Blue Litmus", "🧻 Red Litmus", "🩸 Phenolphthalein", "🩸 Methyl Orange", "🟡 Turmeric", "📄 pH Paper"]
elif typ == "flame":
    chems = [sample_prop, "🥢 Platinum Wire", "🔥 Bunsen Burner", "🧴 Conc HCl", "👓 Blue Glass"]
else:
    chems = [sample_prop, "🧴 Lime Water", "🧴 FeSO4", "🧴 Conc H2SO4", "🧴 NaOH", "🔥 Bunsen Burner", "🕯️ Glowing Splint"]
chems = list(dict.fromkeys(chems))
left, right = st.columns([2, 1])
with right:
    st.markdown("### 🧪 Shelf - Test Tubes")
    st.markdown("Tap a test tube to pour:")
    for i, chem in enumerate(chems):
        already = chem in st.session_state.poured
        label = f"✅ 🧪 {chem}" if already else f"🧪 {chem}"
        if st.button(label, key=f"pour_{eid}_{i}", use_container_width=True, disabled=already):
            if len(st.session_state.poured) >= MAX_POUR:
                st.warning(f"Test Tube Full! Max {MAX_POUR} pours.")
            else:
                st.session_state.poured.append(chem)
                st.session_state.pouring = chem
                st.rerun()
    if st.session_state.poured:
        if st.button("🔄 Empty Glassware", use_container_width=True):
            st.session_state.poured = []; st.session_state.pouring = None; st.rerun()
    if st.button("❌ Change Glassware", use_container_width=True):
        st.session_state.container = None; st.session_state.poured = []; st.session_state.pouring = None; st.rerun()
with left:
    st.markdown(f"### {st.session_state.container}")
    if st.session_state.poured:
        st.markdown(f"**Poured:** {' + '.join(st.session_state.poured)}")
    poured = st.session_state.poured
    has_sample = sample_prop in poured
    reagents = [p for p in poured if p != sample_prop]
    is_correct = has_sample and (correct_prop in reagents) and (len(reagents) == 1)
    is_mixed = has_sample and (correct_prop in reagents) and (len(reagents) > 1)
    wrong_found = None
    for p in reagents:
        if p in wrong_map:
            wrong_found = p
            break
    def show(color, height, bubbles=0, flame=None, status="", props="", anim="none"):
        if "Conical" in st.session_state.container:
            return conical_flask(color, height, bubbles=bubbles, flame=flame, label=title, status=status, props_text=props, anim=anim, pouring_chem=st.session_state.pouring or "")
        elif "Beaker" in st.session_state.container:
            return proper_beaker(color, height, bubbles=bubbles, flame=flame, label=title, status=status, props_text=props, anim=anim, pouring_chem=st.session_state.pouring or "")
        else:
            return test_tube(color, height, bubbles=bubbles, flame=flame, label=title, status=status, props_text=props, anim=anim, pouring_chem=st.session_state.pouring or "")
    if not poured:
        st.markdown(show("#e3f2fd", 0, bubbles=0, status="Empty - Tap a test tube on the right to pour", props=f"Container: {st.session_state.container}"), unsafe_allow_html=True)
    elif not has_sample:
        st.markdown(show("#e3f2fd", 35, bubbles=0, status="No Sample - You poured reagent into empty glassware", props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}"), unsafe_allow_html=True)
        st.error(f"You poured {reagents[0] if reagents else ''} into empty glassware. No sample inside, so no reaction. Pour {sample_prop} first, then pour reagent.")
    elif len(reagents) == 0:
        st.markdown(show("#e3f2fd", 35, bubbles=0, status=f"Sample Added - Now pour a reagent", props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}"), unsafe_allow_html=True)
        st.info(f"Sample {sample_prop} is in glassware. Now tap a reagent test tube on the right to pour.")
    elif is_mixed:
        st.markdown(show("#9e9e9e", 58, bubbles=2, status="⚠️ MIXED / CONTAMINATED", props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}", anim="mixed"), unsafe_allow_html=True)
        st.error(f"You mixed {correct_prop} + {wrong_found} together. Empty glassware and pour ONLY 1 reagent after sample.")
    elif is_correct:
        if typ == "flame":
            st.markdown(show(correct_color, 30, bubbles=0, flame="🔥", status="✅ " + correct_status, props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}", anim="flame"), unsafe_allow_html=True)
        elif "CO2" in correct_status or "Gas" in correct_status or "Effervescence" in correct_status:
            st.markdown(show(correct_color, 58, bubbles=6, status="✅ " + correct_status, props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}", anim="gas"), unsafe_allow_html=True)
        elif "PPT" in correct_status:
            st.markdown(show(correct_color, 58, bubbles=2, status="✅ " + correct_status, props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}", anim="ppt"), unsafe_allow_html=True)
        else:
            st.markdown(show(correct_color, 58, bubbles=6, status="✅ " + correct_status, props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}", anim="gas"), unsafe_allow_html=True)
        st.success("✅ Correct Combination! Now go to Page 2 - Viva!")
        if eid not in st.session_state.solved:
            st.session_state.solved.add(eid); st.session_state.score += 1
    elif wrong_found:
        wc, ws, wanim = wrong_map[wrong_found]
        st.markdown(show(wc, 58, bubbles=1, status="❌ " + ws, props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}", anim=wanim), unsafe_allow_html=True)
        st.error(f"You poured {wrong_found} → {ws}")
    else:
        st.markdown(show("#e3f2fd", 45, bubbles=1, status="No chemical yet", props=f"Container: {st.session_state.container} | Poured: {' + '.join(poured)}"), unsafe_allow_html=True)
st.markdown("---")
if st.button("➡️ Go to Page 2: Viva - 5 Questions", type="primary", use_container_width=True):
    st.session_state.page = "viva"; st.rerun()
st.divider()
nc1, nc2 = st.columns(2)
with nc1:
    if idx > 0 and st.button("Previous Experiment", use_container_width=True):
        st.session_state.current_exp = exps[idx-1][0]; st.session_state.container = None; st.session_state.poured = []; st.session_state.pouring = None; st.session_state.page = "practical"; st.rerun()
with nc2:
    if idx < len(exps)-1 and st.button("Next Experiment", use_container_width=True, type="primary"):
        st.session_state.current_exp = exps[idx+1][0]; st.session_state.container = None; st.session_state.poured = []; st.session_state.pouring = None; st.session_state.page = "practical"; st.rerun()
    elif idx == len(exps)-1:
        st.success(f"All Done! Practical Score: {st.session_state.score} / {len(exps)} | Viva Score: {st.session_state.viva_score}")
