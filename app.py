import streamlit as st
st.set_page_config(page_title="Chemical Reaction", page_icon="🧪", layout="wide")
if "selected_class" not in st.session_state: st.session_state.selected_class = None
if "current_exp" not in st.session_state: st.session_state.current_exp = None
if "score" not in st.session_state: st.session_state.score = 0
if "solved" not in st.session_state: st.session_state.solved = set()
if "added_props" not in st.session_state: st.session_state.added_props = []
if "reacted" not in st.session_state: st.session_state.reacted = False
MAX_PROPS = 3
def lab_scene(liquid_color, liquid_height=45, bubbles=2, flame=None, label="", status="", props_text="", anim="none"):
    # ANIMATED CSS
    css = "<style>@keyframes rise{0%{bottom:5px;opacity:0}20%{opacity:1}100%{bottom:110px;opacity:0}} @keyframes fall{0%{top:5px;opacity:1}100%{top:95px;opacity:1}} @keyframes shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-4px)}75%{transform:translateX(4px)}} @keyframes flicker{0%,100%{transform:translateX(-50%) scale(1)}50%{transform:translateX(-50%) scale(1.15)}} .bub{position:absolute;width:12px;height:12px;background:#fff;border:1px solid #333;border-radius:50%;animation:rise 2s infinite} .ppt{position:absolute;width:14px;height:14px;border-radius:50%;animation:fall 2.5s infinite} .shake{animation:shake 0.4s infinite} .flame{animation:flicker 0.5s infinite}</style>"
    bubbles_h = ""
    for i in range(bubbles):
        bubbles_h += f'<div class="bub" style="left:{15+i*22}px; animation-delay:{i*0.4}s;"></div>'
    ppt_h = ""
    if anim == "ppt":
        for i in range(8):
            ppt_h += f'<div class="ppt" style="left:{10+i*18}px; background:{liquid_color}; animation-delay:{i*0.3}s;"></div>'
    if anim == "gas":
        bubbles_h = ""
        for i in range(10):
            bubbles_h += f'<div class="bub" style="left:{8+i*14}px; animation-delay:{i*0.2}s; width:8px; height:8px;"></div>'
    flame_h = ""
    if flame:
        flame_h = f'<div class="flame" style="position:absolute; bottom:15px; left:50%; transform:translateX(-50%); font-size:50px;">{flame}</div>'
    shake_class = " shake" if anim == "mixed" else ""
    html = css + '<div style="display:flex; justify-content:center; background:#0a2a3a; border-radius:20px; padding:15px; height:300px; border:3px solid #00acc1;">'
    html += f'<div class="{shake_class}" style="width:160px; height:230px; border:5px solid #fff; border-top:none; border-radius:0 0 36px 36px; background:rgba(255,255,255,0.08); position:relative; overflow:hidden; margin-top:20px;">'
    html += f'<div style="position:absolute; bottom:0; width:100%; height:{liquid_height}%; background:{liquid_color}; border-top:3px solid #000;">{bubbles_h}{ppt_h}</div>{flame_h}</div></div>'
    html += f'<div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>{status}</b></div>'
    html += f'<center><b>{label}</b><br><small>{props_text}</small></center>'
    return html
EXP_1PUC = [
    ("1", "Salt Analysis - NaCl", "salt", "#29b6f6", "White AgCl PPT Formed!", "🧴 AgNO3", "After adding AgNO3 to NaCl, what ppt forms?", ["White AgCl ppt", "Yellow ppt", "No ppt", "Black ppt"], "White AgCl ppt", "AgNO3 + Cl- → AgCl White ppt.", {"🧴 BaCl2": ("#e3f2fd", "No PPT - BaCl2 + NaCl = No reaction. Solution stays clear, no precipitate.", "none"), "🧴 Dil HCl": ("#e3f2fd", "No change - HCl + NaCl = No reaction. Stays clear.", "none"), "🧴 NaOH": ("#e3f2fd", "No PPT - NaOH + NaCl = No reaction. NaCl is neutral salt, stays clear.", "none"), "🧴 KI": ("#e3f2fd", "No PPT - KI + NaCl = No reaction. Both soluble, stays clear. Watch - liquid stays clear, no bubbles, no ppt.", "none"), "🔥 Bunsen Burner": ("#e3f2fd", "No change on heating - NaCl solution just boils, no colour, no ppt.", "gas")}),
    ("2", "Salt Analysis - CuSO4", "salt", "#03a9f4", "White BaSO4 PPT Formed!", "🧴 BaCl2", "CuSO4 + BaCl2 gives?", ["White BaSO4 ppt", "Red ppt", "No change", "Green gas"], "White BaSO4 ppt", "BaCl2 + SO4 → BaSO4 White ppt.", {"🧴 AgNO3": ("#29b6f6", "No PPT - AgNO3 + CuSO4 = No reaction. Solution stays blue.", "none"), "🧴 NaOH": ("#1565c0", "Blue Cu(OH)2 PPT falling down! - CuSO4 + NaOH → Cu(OH)2 Blue ppt. See blue solid falling to bottom.", "ppt"), "🧴 Dil HCl": ("#29b6f6", "No PPT - HCl + CuSO4 = No reaction. Stays blue.", "none"), "🧴 KI": ("#a1887f", "Brownish ppt - CuSO4 + KI → CuI + I2 Brown. Solution turns brown.", "ppt")}),
    ("3", "Salt Analysis - CaCO3", "salt", "#ffee58", "CO2 Gas - Brisk Effervescence!", "🧴 Dil HCl", "CaCO3 + Dil HCl gives?", ["CO2 - Lime water milky", "H2 pop", "No gas", "Brown gas"], "CO2 - Lime water milky", "CaCO3 + HCl → CO2.", {"🧴 NaOH": ("#f5f5f5", "No gas - NaOH + CaCO3 = No reaction. White solid stays, no bubbles.", "none"), "🧴 AgNO3": ("#f5f5f5", "No gas - AgNO3 + CaCO3 = Slight white ppt, but NO CO2 bubbles.", "ppt"), "🧴 BaCl2": ("#ffffff", "White BaCO3 ppt falling - BaCl2 + CaCO3 → BaCO3 White ppt, but NO gas.", "ppt"), "🧴 KI": ("#f5f5f5", "No gas, No ppt - KI + CaCO3 = No reaction.", "none")}),
    ("4", "Salt Analysis - NH4Cl", "salt", "#9e9e9e", "NH3 Pungent Gas Released!", "🧴 NaOH", "NH4Cl + NaOH on heating gives?", ["NH3 pungent gas", "O2", "Cl2", "CO2"], "NH3 pungent gas", "NH4+ + NaOH → NH3.", {"🧴 Dil HCl": ("#eeeeee", "No gas - HCl + NH4Cl = No reaction. Stays clear, no bubbles.", "none"), "🧴 AgNO3": ("#ffffff", "White AgCl PPT falling - AgNO3 + NH4Cl → AgCl White ppt. You proved Chloride, not Ammonium!", "ppt"), "🧴 BaCl2": ("#eeeeee", "No reaction - BaCl2 + NH4Cl = No ppt, no gas.", "none"), "🧴 KI": ("#eeeeee", "No gas - KI + NH4Cl = No reaction.", "none")}),
    ("5", "Salt Analysis - Na2CO3", "salt", "#ffeb3b", "Brisk CO2 Effervescence!", "🧴 Dil HCl", "Na2CO3 + Acid gives?", ["Brisk CO2 effervescence", "No reaction", "Yellow ppt", "Pop sound"], "Brisk CO2 effervescence", "CO3 + Acid → CO2.", {"🧴 NaOH": ("#ffffff", "No gas - NaOH + Na2CO3 = No reaction. Stays clear, no bubbles.", "none"), "🧴 AgNO3": ("#fff8e1", "White Ag2CO3 PPT falling - AgNO3 + Na2CO3 → Ag2CO3 White ppt. NO gas.", "ppt"), "🧴 BaCl2": ("#ffffff", "White BaCO3 PPT falling - BaCl2 + Na2CO3 → BaCO3 White ppt. NO gas.", "ppt"), "🧴 KI": ("#ffffff", "No gas, No ppt - KI + Na2CO3 = No reaction.", "none")}),
    ("6", "Salt Analysis - KCl", "flame", "#ce93d8", "Lilac Flame - K+ Confirmed!", "🥢 Platinum Wire", "KCl flame test colour?", ["Lilac", "Yellow", "Green", "Red"], "Lilac", "K+ = Lilac.", {"🧴 Conc HCl": ("#263238", "Wire cleaned only - Conc HCl cleans wire, NO flame colour yet.", "none"), "🔥 Bunsen Burner": ("#ce93d8", "Lilac Flame flickering - KCl in flame gives Lilac.", "flame"), "👓 Blue Glass": ("#ce93d8", "Lilac through Blue Glass - Lilac still visible.", "none")}),
    ("7", "Acid-Base - HCl + Blue Litmus", "acid", "#ef9a9a", "Blue Litmus → RED - Acid!", "🧻 Blue Litmus", "HCl (pH 1) + Blue Litmus → ?", ["Blue → Red", "Stays Blue", "Turns Pink", "Turns Green"], "Blue → Red", "Acid turns blue litmus red.", {"🧻 Red Litmus": ("#ef9a9a", "Red Litmus stays RED - No change. Watch - liquid stays same red, no colour change.", "none"), "🩸 Phenolphthalein": ("#ffffff", "Colorless - Phenolphthalein is colorless in acid. No pink, liquid stays clear.", "none"), "🩸 Methyl Orange": ("#ff7043", "RED - Methyl Orange turns Red in acid. Also shows acid.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - Turmeric shows no change in acid.", "none"), "📄 pH Paper": ("#ef9a9a", "pH Paper turns RED - pH 1.", "none")}),
    ("8", "Acid-Base - NaOH + Red Litmus", "acid", "#90caf9", "Red Litmus → BLUE - Base!", "🧻 Red Litmus", "NaOH (pH 13) + Red Litmus → ?", ["Red → Blue", "Stays Red", "Turns Yellow", "No change"], "Red → Blue", "Base turns red litmus blue.", {"🧻 Blue Litmus": ("#90caf9", "Blue Litmus stays BLUE - No change.", "none"), "🩸 Phenolphthalein": ("#f48fb1", "PINK - Phenolphthalein turns Pink in base. Also proves base.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Methyl Orange turns Yellow in base. Not Blue.", "none"), "🟡 Turmeric": ("#b71c1c", "Reddish-Brown - Turmeric turns Reddish-Brown in base.", "none"), "📄 pH Paper": ("#1a237e", "pH Paper turns DARK BLUE - pH 13.", "none")}),
    ("9", "Acid-Base - NaOH + Phenolphthalein", "acid", "#f48fb1", "PINK - Base Confirmed!", "🩸 Phenolphthalein", "NaOH + Phenolphthalein → ?", ["Pink", "Colorless", "Yellow", "Red"], "Pink", "Phenolphthalein pink in base.", {"🧻 Blue Litmus": ("#90caf9", "Stays BLUE - No pink.", "none"), "🧻 Red Litmus": ("#90caf9", "Red → BLUE - Not Pink.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Not Pink.", "none"), "🟡 Turmeric": ("#b71c1c", "Reddish-Brown - Not Pink.", "none"), "📄 pH Paper": ("#1a237e", "Dark Blue - pH 13, not Pink.", "none")}),
    ("10", "Acid-Base - HCl + Methyl Orange", "acid", "#ff7043", "RED - Acid Confirmed!", "🩸 Methyl Orange", "HCl + Methyl Orange → ?", ["Red", "Yellow", "Pink", "Blue"], "Red", "Methyl Orange red in acid.", {"🩸 Phenolphthalein": ("#ffffff", "Colorless - No colour in acid.", "none"), "🧻 Red Litmus": ("#ef9a9a", "Stays RED - No change.", "none"), "🧻 Blue Litmus": ("#ef9a9a", "Blue → RED - Also proves acid.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - No change.", "none"), "📄 pH Paper": ("#ef9a9a", "pH Paper RED - pH 1.", "none")}),
    ("11", "Acid-Base - Baking Soda + Turmeric", "acid", "#b71c1c", "Reddish Brown - Base!", "🟡 Turmeric", "Baking Soda (Base) + Turmeric → ?", ["Yellow → Reddish Brown", "Stays Yellow", "Turns Blue", "Turns Pink"], "Yellow → Reddish Brown", "Turmeric reddish-brown in base.", {"📄 pH Paper": ("#a5d6a7", "pH Paper turns GREEN - pH ~8.", "none"), "🧻 Red Litmus": ("#90caf9", "Red → BLUE - Not Reddish-Brown.", "none"), "🩸 Phenolphthalein": ("#f48fb1", "Light PINK - Not Reddish-Brown.", "none"), "🩸 Methyl Orange": ("#ffeb3b", "YELLOW - Stays Yellow.", "none")}),
    ("12", "Acid-Base - Vinegar pH Test", "acid", "#ff7043", "pH 4 - Weak Acid!", "📄 pH Paper", "Vinegar pH is?", ["pH 4 - Weak Acid", "pH 13 - Base", "pH 7 - Neutral", "pH 1 - Strong Acid"], "pH 4 - Weak Acid", "Vinegar weak acid pH ~4.", {"🧻 Blue Litmus": ("#ef9a9a", "Blue → RED - Proves acid, but not pH 4.", "none"), "🧻 Red Litmus": ("#ef9a9a", "Stays RED - No change.", "none"), "🩸 Phenolphthalein": ("#ffffff", "Colorless - No pH value.", "none"), "🩸 Methyl Orange": ("#ff7043", "RED / ORANGE - Not exact pH 4.", "none"), "🟡 Turmeric": ("#ffeb3b", "Stays YELLOW - No change.", "none")}),
    ("13", "Flame Test - Sodium", "flame", "#ffeb3b", "Golden Yellow Flame!", "🔥 Bunsen Burner", "Sodium flame colour?", ["Golden Yellow", "Lilac", "Green", "Brick Red"], "Golden Yellow", "Na+ = Golden Yellow.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame. Need Bunsen Burner.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#ffeb3b", "Golden Yellow STILL visible through Blue Glass.", "none")}),
    ("14", "Flame Test - Potassium", "flame", "#ce93d8", "Lilac Flame!", "🔥 Bunsen Burner", "Potassium flame colour?", ["Lilac", "Yellow", "Red", "Green"], "Lilac", "K+ = Lilac.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#ce93d8", "Lilac through Blue Glass - Clearer.", "none")}),
    ("15", "Flame Test - Calcium", "flame", "#ff8a65", "Brick Red Flame!", "🔥 Bunsen Burner", "Calcium flame colour?", ["Brick Red", "Apple Green", "Yellow", "Blue"], "Brick Red", "Ca2+ = Brick Red.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#ff8a65", "Brick Red - Appears dull.", "none")}),
    ("16", "Flame Test - Barium", "flame", "#a5d6a7", "Apple Green Flame!", "🔥 Bunsen Burner", "Barium flame colour?", ["Apple Green", "Crimson", "Yellow", "Lilac"], "Apple Green", "Ba2+ = Apple Green.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#a5d6a7", "Green - Bluish-Green.", "none")}),
    ("17", "Flame Test - Strontium", "flame", "#ef5350", "Crimson Red Flame!", "🔥 Bunsen Burner", "Strontium flame colour?", ["Crimson Red", "Green", "Yellow", "Blue"], "Crimson Red", "Sr2+ = Crimson Red.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#ef5350", "Crimson - Appears dull.", "none")}),
    ("18", "Flame Test - Copper", "flame", "#4dd0e1", "Bluish Green Flame!", "🔥 Bunsen Burner", "Copper flame colour?", ["Bluish Green", "Yellow", "Red", "White"], "Bluish Green", "Cu2+ = Bluish Green.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.", "none"), "🧴 Conc HCl": ("#263238", "Wire cleaned - No flame colour.", "none"), "👓 Blue Glass": ("#4dd0e1", "Bluish-Green - Still Bluish-Green.", "none")}),
    ("19", "Gas Test - CO2 Lime Water", "gas", "#e0f2f1", "Milky White - CO2 Confirmed!", "🧴 Lime Water", "CO2 + Lime water → ?", ["Milky White", "Pink", "No change", "Black"], "Milky White", "Ca(OH)2 + CO2 → CaCO3 milky.", {"🧴 NaOH": ("#ffffff", "No milky - NaOH + CO2 → Na2CO3 soluble, NO milky ppt. Watch - liquid stays clear, no white.", "none"), "🧴 FeSO4": ("#a5d6a7", "Green solution - FeSO4 + CO2 = No reaction. Stays green, no milky.", "none"), "🧴 Conc H2SO4": ("#ffffff", "No milky - Conc H2SO4 does NOT test CO2.", "none"), "🕯️ Glowing Splint": ("#ffffff", "Splint goes OUT - CO2 does NOT support burning.", "none")}),
]
EXP_2PUC = EXP_1PUC + [
    ("20", "Salt Analysis - Pb(NO3)2", "salt", "#ffee58", "Yellow PbI2 - Golden Rain!", "🧴 KI", "Pb(NO3)2 + KI gives?", ["Yellow PbI2 - Golden Rain", "White ppt", "No ppt", "Black ppt"], "Yellow PbI2 - Golden Rain", "Pb2+ + 2KI → PbI2 Yellow.", {"🧴 AgNO3": ("#ffffff", "White ppt - No Golden Rain.", "ppt"), "🧴 BaCl2": ("#ffffff", "White PbCl2 PPT falling - White, NOT Yellow Golden Rain.", "ppt"), "🧴 Dil HCl": ("#ffffff", "White PbCl2 PPT falling - White, NOT Yellow.", "ppt"), "🧴 NaOH": ("#ffffff", "White Pb(OH)2 PPT falling - White, NOT Yellow.", "ppt")}),
    ("21", "Salt Analysis - FeSO4", "salt", "#a5d6a7", "Green Fe(OH)2 → Brown!", "🧴 NaOH", "FeSO4 + NaOH gives?", ["Green Fe(OH)2 → Brown", "White ppt", "Blue ppt", "No ppt"], "Green Fe(OH)2 → Brown", "Fe2+ green ppt → brown.", {"🧴 BaCl2": ("#ffffff", "White BaSO4 PPT falling - You proved Sulphate, NOT Iron!", "ppt"), "🧴 AgNO3": ("#ffffff", "White ppt - Slight white, not Green.", "ppt"), "🧴 Dil HCl": ("#a5d6a7", "No ppt - Stays light green, no bubbles.", "none"), "🧴 KI": ("#a5d6a7", "No ppt - Stays green.", "none")}),
    ("22", "Gas Test - Brown Ring Test", "gas", "#8d6e63", "Brown Ring Formed - Nitrate!", "🧴 FeSO4", "Brown Ring Test confirms?", ["Nitrate NO3-", "Chloride", "Sulphate", "Carbonate"], "Nitrate NO3-", "NO3- + FeSO4 + H2SO4 → Brown Ring.", {"🧴 Lime Water": ("#ffffff", "No Brown Ring - Lime Water + Nitrate = No reaction.", "none"), "🧴 NaOH": ("#ffffff", "No Brown Ring - No reaction.", "none"), "🧴 Conc H2SO4": ("#ffffff", "No Brown Ring alone - Need FeSO4 + H2SO4 together.", "none"), "🧴 BaCl2": ("#ffffff", "White BaSO4 ppt if Sulphate, but NO Brown Ring.", "ppt")}),
]
st.markdown("<h1 style='text-align:center;'>Chemical Reaction</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;'>Select Your Class</h3>", unsafe_allow_html=True)
if st.session_state.selected_class is None:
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
t2.markdown(f"Score: {st.session_state.score} / {len(exps)} | Solved: {len(st.session_state.solved)}")
if t3.button("Change Class"):
    st.session_state.selected_class = None; st.session_state.current_exp = None; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
if st.session_state.current_exp is None:
    st.markdown(f"### {st.session_state.selected_class} - All Experiments - Click One to Play")
    st.progress(len(st.session_state.solved) / len(exps))
    for exp in exps:
        eid = exp[0]; title = exp[1]
        done = "✅" if eid in st.session_state.solved else f"▶️ Exp {eid}"
        if st.button(f"{done}  {title}", key=f"list_{eid}", use_container_width=True):
            st.session_state.current_exp = eid; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
    st.stop()
exp = next(e for e in exps if e[0] == st.session_state.current_exp)
eid, title, typ, correct_color, correct_status, correct_prop, q, opts, correct, expl, wrong_map = exp
idx = exps.index(exp)
if st.button("⬅️ Back to All Experiments"):
    st.session_state.current_exp = None; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
st.markdown(f"### Experiment {eid} / {len(exps)} - {title}")
st.progress((idx+1)/len(exps))
st.info("💡 Limited Lab: You can add MAX 3 equipments only. Choose wisely like real lab!")
st.markdown(f"#### 🧰 Equipments - Click to Select ( {len(st.session_state.added_props)} / {MAX_PROPS} used ):")
st.progress(len(st.session_state.added_props) / MAX_PROPS)
if typ == "salt":
    props = ["🧪 Test Tube", "⚗️ Beaker", "🧴 AgNO3", "🧴 BaCl2", "🧴 Dil HCl", "🧴 NaOH", "🧴 KI", "🔥 Bunsen Burner"]
elif typ == "acid":
    props = ["🧪 Test Tube", "⚗️ Beaker", "🧻 Blue Litmus", "🧻 Red Litmus", "🩸 Phenolphthalein", "🩸 Methyl Orange", "🟡 Turmeric", "📄 pH Paper"]
elif typ == "flame":
    props = ["🧪 Test Tube", "🥢 Platinum Wire", "🔥 Bunsen Burner", "🧴 Conc HCl", "👓 Blue Glass"]
else:
    props = ["🧪 Test Tube", "⚗️ Beaker", "🧴 Lime Water", "🧴 FeSO4", "🧴 Conc H2SO4", "🧴 NaOH", "🔥 Bunsen Burner", "🕯️ Glowing Splint"]
pcols = st.columns(4)
for i, prop in enumerate(props):
    with pcols[i % 4]:
        already = prop in st.session_state.added_props
        label = f"✅ {prop}" if already else prop
        if st.button(label, key=f"prop_{eid}_{i}", use_container_width=True, disabled=already):
            if len(st.session_state.added_props) >= MAX_PROPS:
                st.warning(f"⚠️ LIMIT REACHED! Max {MAX_PROPS} equipments only. Remove one to add another.")
            else:
                st.session_state.added_props.append(prop)
                st.session_state.reacted = True
                st.rerun()
if st.session_state.added_props:
    st.markdown(f"**Selected Equipments ({len(st.session_state.added_props)}/{MAX_PROPS}):** {' + '.join(st.session_state.added_props)}")
    rc = st.columns(len(st.session_state.added_props))
    for j, p in enumerate(list(st.session_state.added_props)):
        with rc[j]:
            if st.button(f"❌ Remove {p}", key=f"rem_{eid}_{j}", use_container_width=True):
                st.session_state.added_props.remove(p)
                if len(st.session_state.added_props) == 0:
                    st.session_state.reacted = False
                st.rerun()
    if st.button("Clear All Equipments"):
        st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
else:
    st.info("Click equipments above to select.")
reagents_added = [p for p in st.session_state.added_props if p == correct_prop or p in wrong_map]
is_correct = (correct_prop in st.session_state.added_props) and (len(reagents_added) == 1)
is_mixed = (correct_prop in st.session_state.added_props) and (len(reagents_added) > 1)
wrong_found = None
for p in st.session_state.added_props:
    if p in wrong_map:
        wrong_found = p
        break
if st.session_state.reacted:
    if is_mixed:
        st.markdown(lab_scene("#9e9e9e", 58, bubbles=2, label=title, status="⚠️ MIXED / CONTAMINATED - Correct + Wrong together! Watch - beaker shaking, dirty grey!", props_text="Equipments: " + " + ".join(st.session_state.added_props), anim="mixed"), unsafe_allow_html=True)
        st.error(f"⚠️ You mixed {correct_prop} + {wrong_found} together. Beaker is shaking - contaminated! Remove one and try ONLY 1 reagent to see its animation.")
    elif is_correct:
        if typ == "flame":
            st.markdown(lab_scene(correct_color, 30, bubbles=0, flame="🔥", label=title, status="✅ CORRECT! " + correct_status, props_text="Equipments: " + " + ".join(st.session_state.added_props), anim="flame"), unsafe_allow_html=True)
        elif "CO2" in correct_status or "Gas" in correct_status or "Effervescence" in correct_status:
            st.markdown(lab_scene(correct_color, 58, bubbles=6, label=title, status="✅ CORRECT! " + correct_status, props_text="Equipments: " + " + ".join(st.session_state.added_props), anim="gas"), unsafe_allow_html=True)
        elif "PPT" in correct_status:
            st.markdown(lab_scene(correct_color, 58, bubbles=2, label=title, status="✅ CORRECT! " + correct_status, props_text="Equipments: " + " + ".join(st.session_state.added_props), anim="ppt"), unsafe_allow_html=True)
        else:
            st.markdown(lab_scene(correct_color, 58, bubbles=6, label=title, status="✅ CORRECT! " + correct_status, props_text="Equipments: " + " + ".join(st.session_state.added_props), anim="gas"), unsafe_allow_html=True)
        st.success("✅ CORRECT COMBINATION! Watch the animation - This is the real result. Now answer below.")
    elif wrong_found:
        wc, ws, wanim = wrong_map[wrong_found]
        st.markdown(lab_scene(wc, 58, bubbles=1, label=title, status="❌ WRONG - Watch Animation: " + ws, props_text="You selected: " + " + ".join(st.session_state.added_props), anim=wanim), unsafe_allow_html=True)
        st.markdown("### 🔬 What Actually Happened - Watch Animation Above:")
        for p in st.session_state.added_props:
            if p in wrong_map:
                w_col, w_text, w_anim2 = wrong_map[p]
                if w_anim2 == "ppt":
                    st.error(f"🎬 You added {p} → {w_text} | Animation: Solid particles falling down to bottom!")
                elif w_anim2 == "gas":
                    st.error(f"🎬 You added {p} → {w_text} | Animation: Bubbles rising up!")
                else:
                    st.error(f"🎬 You added {p} → {w_text} | Animation: Liquid stays still, no bubbles, no ppt - NO REACTION!")
            elif p == correct_prop:
                st.success(f"You added {p} → CORRECT: {correct_status}")
            elif p in ["🧪 Test Tube", "⚗️ Beaker"]:
                st.info(f"{p} → Just a container. No chemical reaction.")
            elif p in ["🔥 Bunsen Burner", "🥢 Platinum Wire", "👓 Blue Glass", "🕯️ Glowing Splint"]:
                st.info(f"{p} → Only equipment / heating. No chemical by itself.")
        st.warning("👆 Watch the beaker above - it is animating the REAL result for YOUR chemical.")
    else:
        st.markdown(lab_scene("#e3f2fd", 45, bubbles=1, label=title, status="No reagent yet - Select a chemical equipment!", props_text="Equipments: " + " + ".join(st.session_state.added_props)), unsafe_allow_html=True)
        st.info("You selected only equipment. Now select a chemical / indicator equipment.")
else:
    st.markdown(lab_scene("#e3f2fd", 45, bubbles=1, label="Empty Test Tube", status="No equipments selected yet"), unsafe_allow_html=True)
st.markdown("#### Step 2: What did you observe?")
ans = st.radio(q, opts, index=None, key=f"ans_{eid}")
if st.button("Check My Answer", type="primary", use_container_width=True):
    if ans is None:
        st.warning("⚠️ Please select an answer first - No default answer!")
    elif ans == correct:
        st.balloons()
        st.success(f"🎉 Correct! +1 Point | {expl}")
        if eid not in st.session_state.solved:
            st.session_state.solved.add(eid); st.session_state.score += 1
    else:
        st.error(f"❌ Wrong! Try again. Hint: {expl}")
st.divider()
nc1, nc2 = st.columns(2)
with nc1:
    if idx > 0 and st.button("Previous Experiment", use_container_width=True):
        st.session_state.current_exp = exps[idx-1][0]; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
with nc2:
    if idx < len(exps)-1 and st.button("Next Experiment", use_container_width=True, type="primary"):
        st.session_state.current_exp = exps[idx+1][0]; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
    elif idx == len(exps)-1:
        st.success(f"All Done! Final Score: {st.session_state.score} / {len(exps)}")
