import streamlit as st
st.set_page_config(page_title="Chemical Reaction", page_icon="🧪", layout="wide")
if "selected_class" not in st.session_state: st.session_state.selected_class = None
if "current_exp" not in st.session_state: st.session_state.current_exp = None
if "score" not in st.session_state: st.session_state.score = 0
if "solved" not in st.session_state: st.session_state.solved = set()
if "added_props" not in st.session_state: st.session_state.added_props = []
if "reacted" not in st.session_state: st.session_state.reacted = False
MAX_PROPS = 3
def lab_scene(liquid_color, liquid_height=45, bubbles=2, flame=None, label="", status="", props_text=""):
    bubbles_h = ""
    for i in range(bubbles):
        bubbles_h += '<div style="position:absolute; left:' + str(15+i*22) + 'px; bottom:15px; width:12px; height:12px; background:#fff; border:1px solid #333; border-radius:50%;"></div>'
    flame_h = ""
    if flame:
        flame_h = '<div style="position:absolute; bottom:15px; left:50%; transform:translateX(-50%); font-size:50px;">' + flame + '</div>'
    html = '<div style="display:flex; justify-content:center; background:#0a2a3a; border-radius:20px; padding:15px; height:300px; border:3px solid #00acc1;">'
    html += '<div style="width:160px; height:230px; border:5px solid #fff; border-top:none; border-radius:0 0 36px 36px; background:rgba(255,255,255,0.08); position:relative; overflow:hidden; margin-top:20px;">'
    html += '<div style="position:absolute; bottom:0; width:100%; height:' + str(liquid_height) + '%; background:' + liquid_color + '; border-top:3px solid #000;">' + bubbles_h + '</div>' + flame_h + '</div></div>'
    html += '<div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>' + status + '</b></div>'
    html += '<center><b>' + label + '</b><br><small>' + props_text + '</small></center>'
    return html
EXP_1PUC = [
    ("1", "Salt Analysis - NaCl", "salt", "#29b6f6", "White AgCl PPT Formed!", "🧴 AgNO3", "After adding AgNO3 to NaCl, what ppt forms?", ["White AgCl ppt", "Yellow ppt", "No ppt", "Black ppt"], "White AgCl ppt", "AgNO3 + Cl- → AgCl White ppt.", {"🧴 BaCl2": ("#e3f2fd", "No PPT - BaCl2 does NOT react with NaCl. Stays clear."), "🧴 Dil HCl": ("#e3f2fd", "No change - HCl + NaCl = No reaction."), "🧴 NaOH": ("#e3f2fd", "No PPT - NaOH + NaCl = No reaction."), "🧴 KI": ("#e3f2fd", "No PPT - KI + NaCl = No reaction.")}),
    ("2", "Salt Analysis - CuSO4", "salt", "#03a9f4", "White BaSO4 PPT Formed!", "🧴 BaCl2", "CuSO4 + BaCl2 gives?", ["White BaSO4 ppt", "Red ppt", "No change", "Green gas"], "White BaSO4 ppt", "BaCl2 + SO4 → BaSO4 White ppt.", {"🧴 AgNO3": ("#29b6f6", "No PPT - AgNO3 does NOT test Sulphate. Stays Blue."), "🧴 NaOH": ("#1565c0", "Blue Cu(OH)2 PPT - Not BaSO4 test. Wrong reagent!"), "🧴 Dil HCl": ("#29b6f6", "No PPT - Stays Blue.")}),
    ("3", "Salt Analysis - CaCO3", "salt", "#ffee58", "CO2 Gas - Brisk Effervescence!", "🧴 Dil HCl", "CaCO3 + Dil HCl gives?", ["CO2 - Lime water milky", "H2 pop", "No gas", "Brown gas"], "CO2 - Lime water milky", "CaCO3 + HCl → CO2.", {"🧴 NaOH": ("#f5f5f5", "No gas - NaOH + CaCO3 = No reaction."), "🧴 AgNO3": ("#f5f5f5", "No gas - Wrong reagent.")}),
    ("4", "Salt Analysis - NH4Cl", "salt", "#9e9e9e", "NH3 Pungent Gas Released!", "🧴 NaOH", "NH4Cl + NaOH on heating gives?", ["NH3 pungent gas", "O2", "Cl2", "CO2"], "NH3 pungent gas", "NH4+ + NaOH → NH3.", {"🧴 Dil HCl": ("#eeeeee", "No gas - Acid + NH4Cl = No reaction."), "🧴 AgNO3": ("#eeeeee", "White AgCl ppt - Tests Cl-, not NH4+. Wrong test!")}),
    ("5", "Salt Analysis - Na2CO3", "salt", "#ffeb3b", "Brisk CO2 Effervescence!", "🧴 Dil HCl", "Na2CO3 + Acid gives?", ["Brisk CO2 effervescence", "No reaction", "Yellow ppt", "Pop sound"], "Brisk CO2 effervescence", "CO3 + Acid → CO2.", {"🧴 NaOH": ("#ffffff", "No gas - Base + Carbonate = No reaction."), "🧴 AgNO3": ("#ffffff", "White Ag2CO3 ppt - Not CO2 test!")}),
    ("6", "Salt Analysis - KCl", "flame", "#ce93d8", "Lilac Flame - K+ Confirmed!", "🥢 Platinum Wire", "KCl flame test colour?", ["Lilac", "Yellow", "Green", "Red"], "Lilac", "K+ = Lilac.", {"🧴 Conc HCl": ("#263238", "Wire cleaned only. No flame yet - Add Bunsen Burner.")}),
    ("7", "Acid-Base - HCl + Blue Litmus", "acid", "#ef9a9a", "Blue Litmus → RED - Acid!", "🧻 Blue Litmus", "HCl (pH 1) + Blue Litmus → ?", ["Blue → Red", "Stays Blue", "Turns Pink", "Turns Green"], "Blue → Red", "Acid turns blue litmus red.", {"🧻 Red Litmus": ("#ef9a9a", "Red Litmus stays RED in acid - No change. Wrong paper!"), "🩸 Phenolphthalein": ("#ffffff", "Colorless in acid - No pink. Wrong indicator!"), "🩸 Methyl Orange": ("#ff7043", "Red in acid - Also shows acid, but question asks Litmus.")}),
    ("8", "Acid-Base - NaOH + Red Litmus", "acid", "#90caf9", "Red Litmus → BLUE - Base!", "🧻 Red Litmus", "NaOH (pH 13) + Red Litmus → ?", ["Red → Blue", "Stays Red", "Turns Yellow", "No change"], "Red → Blue", "Base turns red litmus blue.", {"🧻 Blue Litmus": ("#90caf9", "Blue Litmus stays BLUE in base - No change. Wrong paper!"), "🩸 Phenolphthalein": ("#f48fb1", "Pink in base - Also shows base, but question asks Litmus.")}),
    ("9", "Acid-Base - NaOH + Phenolphthalein", "acid", "#f48fb1", "PINK - Base Confirmed!", "🩸 Phenolphthalein", "NaOH + Phenolphthalein → ?", ["Pink", "Colorless", "Yellow", "Red"], "Pink", "Phenolphthalein pink in base.", {"🧻 Blue Litmus": ("#90caf9", "Stays Blue - No pink. Wrong indicator!"), "🩸 Methyl Orange": ("#ffeb3b", "Yellow in base - Not pink. Wrong indicator!")}),
    ("10", "Acid-Base - HCl + Methyl Orange", "acid", "#ff7043", "RED - Acid Confirmed!", "🩸 Methyl Orange", "HCl + Methyl Orange → ?", ["Red", "Yellow", "Pink", "Blue"], "Red", "Methyl Orange red in acid.", {"🩸 Phenolphthalein": ("#ffffff", "Colorless in acid - Wrong indicator!")}),
    ("11", "Acid-Base - Baking Soda + Turmeric", "acid", "#b71c1c", "Reddish Brown - Base!", "🟡 Turmeric", "Baking Soda (Base) + Turmeric → ?", ["Yellow → Reddish Brown", "Stays Yellow", "Turns Blue", "Turns Pink"], "Yellow → Reddish Brown", "Turmeric reddish-brown in base.", {"📄 pH Paper": ("#a5d6a7", "pH ~8 Green - Shows base, but not turmeric colour.")}),
    ("12", "Acid-Base - Vinegar pH Test", "acid", "#ff7043", "pH 4 - Weak Acid!", "📄 pH Paper", "Vinegar pH is?", ["pH 4 - Weak Acid", "pH 13 - Base", "pH 7 - Neutral", "pH 1 - Strong Acid"], "pH 4 - Weak Acid", "Vinegar weak acid pH ~4.", {"🧻 Blue Litmus": ("#ef9a9a", "Blue → Red - Shows acid, but not exact pH.")}),
    ("13", "Flame Test - Sodium", "flame", "#ffeb3b", "Golden Yellow Flame!", "🔥 Bunsen Burner", "Sodium flame colour?", ["Golden Yellow", "Lilac", "Green", "Brick Red"], "Golden Yellow", "Na+ = Golden Yellow.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame. Add Bunsen Burner!")}),
    ("14", "Flame Test - Potassium", "flame", "#ce93d8", "Lilac Flame!", "🔥 Bunsen Burner", "Potassium flame colour?", ["Lilac", "Yellow", "Red", "Green"], "Lilac", "K+ = Lilac.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.")}),
    ("15", "Flame Test - Calcium", "flame", "#ff8a65", "Brick Red Flame!", "🔥 Bunsen Burner", "Calcium flame colour?", ["Brick Red", "Apple Green", "Yellow", "Blue"], "Brick Red", "Ca2+ = Brick Red.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.")}),
    ("16", "Flame Test - Barium", "flame", "#a5d6a7", "Apple Green Flame!", "🔥 Bunsen Burner", "Barium flame colour?", ["Apple Green", "Crimson", "Yellow", "Lilac"], "Apple Green", "Ba2+ = Apple Green.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.")}),
    ("17", "Flame Test - Strontium", "flame", "#ef5350", "Crimson Red Flame!", "🔥 Bunsen Burner", "Strontium flame colour?", ["Crimson Red", "Green", "Yellow", "Blue"], "Crimson Red", "Sr2+ = Crimson Red.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.")}),
    ("18", "Flame Test - Copper", "flame", "#4dd0e1", "Bluish Green Flame!", "🔥 Bunsen Burner", "Copper flame colour?", ["Bluish Green", "Yellow", "Red", "White"], "Bluish Green", "Cu2+ = Bluish Green.", {"🥢 Platinum Wire": ("#263238", "Wire alone - No flame.")}),
    ("19", "Gas Test - CO2 Lime Water", "gas", "#e0f2f1", "Milky White - CO2 Confirmed!", "🧴 Lime Water", "CO2 + Lime water → ?", ["Milky White", "Pink", "No change", "Black"], "Milky White", "Ca(OH)2 + CO2 → CaCO3 milky.", {"🧴 NaOH": ("#ffffff", "No milky - NaOH absorbs CO2, but no milky ppt. Wrong reagent!")}),
]
EXP_2PUC = EXP_1PUC + [
    ("20", "Salt Analysis - Pb(NO3)2", "salt", "#ffee58", "Yellow PbI2 - Golden Rain!", "🧴 KI", "Pb(NO3)2 + KI gives?", ["Yellow PbI2 - Golden Rain", "White ppt", "No ppt", "Black ppt"], "Yellow PbI2 - Golden Rain", "Pb2+ + 2KI → PbI2 Yellow.", {"🧴 AgNO3": ("#ffffff", "White ppt - Not Golden Rain. Wrong!"), "🧴 BaCl2": ("#ffffff", "White PbCl2 ppt - Not Golden Rain.")}),
    ("21", "Salt Analysis - FeSO4", "salt", "#a5d6a7", "Green Fe(OH)2 → Brown!", "🧴 NaOH", "FeSO4 + NaOH gives?", ["Green Fe(OH)2 → Brown", "White ppt", "Blue ppt", "No ppt"], "Green Fe(OH)2 → Brown", "Fe2+ green ppt → brown.", {"🧴 BaCl2": ("#ffffff", "White BaSO4 ppt - Tests Sulphate, not Iron. Wrong!")}),
    ("22", "Gas Test - Brown Ring Test", "gas", "#8d6e63", "Brown Ring Formed - Nitrate!", "🧴 FeSO4", "Brown Ring Test confirms?", ["Nitrate NO3-", "Chloride", "Sulphate", "Carbonate"], "Nitrate NO3-", "NO3- + FeSO4 + H2SO4 → Brown Ring.", {"🧴 Lime Water": ("#ffffff", "No brown ring - Lime water tests CO2, not Nitrate.")}),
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
        st.markdown(lab_scene("#9e9e9e", 58, bubbles=2, label=title, status="⚠️ MIXED / CONTAMINATED - Correct + Wrong together! Result cannot be trusted.", props_text="Equipments: " + " + ".join(st.session_state.added_props)), unsafe_allow_html=True)
        st.error(f"⚠️ You mixed {correct_prop} + {wrong_found} together. In real lab this is contaminated! Remove one reagent and try again with ONLY 1 reagent.")
    elif is_correct:
        if typ == "flame":
            st.markdown(lab_scene(correct_color, 30, bubbles=0, flame="🔥", label=title, status="✅ CORRECT! " + correct_status, props_text="Equipments: " + " + ".join(st.session_state.added_props)), unsafe_allow_html=True)
        else:
            st.markdown(lab_scene(correct_color, 58, bubbles=6, label=title, status="✅ CORRECT! " + correct_status, props_text="Equipments: " + " + ".join(st.session_state.added_props)), unsafe_allow_html=True)
        st.success("✅ CORRECT COMBINATION! This is the real result. Now answer below.")
    elif wrong_found:
        wc, ws = wrong_map[wrong_found]
        st.markdown(lab_scene(wc, 58, bubbles=1, label=title, status="❌ WRONG COMBINATION - Explore: " + ws, props_text="You selected: " + " + ".join(st.session_state.added_props)), unsafe_allow_html=True)
        st.warning(f"🔍 Explore: You added {wrong_found} → {ws} Remove it and try correct equipment!")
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
