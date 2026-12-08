import streamlit as st
import streamlit.components.v1 as components
import time

st.set_page_config(page_title="Chemical Reaction", page_icon="🧪", layout="wide")

if "selected_class" not in st.session_state: st.session_state.selected_class = None
if "current_exp" not in st.session_state: st.session_state.current_exp = None
if "score" not in st.session_state: st.session_state.score = 0
if "solved" not in st.session_state: st.session_state.solved = set()
if "added_props" not in st.session_state: st.session_state.added_props = []
if "reacted" not in st.session_state: st.session_state.reacted = False

# --- GRAPHICS - NO DROPPER, ONLY TEST TUBE + PROPS EFFECT ---
def lab_scene(liquid_color="#e3f2fd", liquid_height=45, bubbles=2, flame=None, label="", status="", props_text=""):
    bubbles_h = "".join([f'<div style="position:absolute; left:{15+i*22}px; bottom:15px; width:10px; height:10px; background:rgba(255,255,255,0.95); border-radius:50%; animation: rise 1.8s infinite; animation-delay:{i*0.3}s"></div>' for i in range(bubbles)])
    flame_h = f'<div style="position:absolute; bottom:15px; left:50%; transform:translateX(-50%); font-size:50px; animation: flicker 0.25s infinite; filter: drop-shadow(0 0 25px {flame});">{flame}</div>' if flame else ""
    return f"""<style>@keyframes rise{{0%{{bottom:12px; opacity:1}} 100%{{bottom:140px; opacity:0}}}} @keyframes flicker{{0%{{transform:translateX(-50%) scale(1)}} 50%{{transform:translateX(-50%) scale(1.18)}} 100%{{transform:translateX(-50%) scale(1)}}}} .lab-bg{{display:flex; justify-content:center; background:linear-gradient(180deg,#0f3446,#1a5a7a 55%,#2a8fb5); border-radius:20px; padding:15px; position:relative; height:300px; overflow:hidden;}} .tube{{width:150px; height:220px; border:4px solid #fff; border-top:none; border-radius:0 0 32px 32px; background:rgba(255,255,255,0.92); position:relative; overflow:hidden; margin-top:25px;}} .liquid{{position:absolute; bottom:0; width:100%;}}</style>
    <div class="lab-bg"><div class="tube"><div class="liquid" style="height:{liquid_height}%; background:{liquid_color}">{bubbles_h}</div>{flame_h}</div></div>
    <div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px;"><b>{status}</b></div>
    <center><b>{label}</b><br><small>{props_text}</small></center>"""

EXP_1PUC = [
    ("1", "Salt Analysis - NaCl", "salt", "#e1f5fe", "After adding AgNO3 to NaCl, what ppt forms?", ["White AgCl ppt", "Yellow ppt", "No ppt", "Black ppt"], "White AgCl ppt", "AgNO3 + Cl- → AgCl White ppt, soluble in NH4OH."),
    ("2", "Salt Analysis - CuSO4", "salt", "#03a9f4", "CuSO4 + BaCl2 gives?", ["White BaSO4 ppt", "Red ppt", "No change", "Green gas"], "White BaSO4 ppt", "BaCl2 + SO4²⁻ → BaSO4 White ppt."),
    ("3", "Salt Analysis - CaCO3", "salt", "#f5f5f5", "CaCO3 + Dil HCl gives?", ["CO2 - Lime water milky", "H2 pop", "No gas", "Brown gas"], "CO2 - Lime water milky", "CaCO3 + HCl → CO2. Lime water milky."),
    ("4", "Salt Analysis - NH4Cl", "salt", "#eeeeee", "NH4Cl + NaOH on heating gives?", ["NH3 pungent gas", "O2", "Cl2", "CO2"], "NH3 pungent gas", "NH4+ + NaOH → NH3 pungent, red litmus blue."),
    ("5", "Salt Analysis - Na2CO3", "salt", "#ffffff", "Na2CO3 + Acid gives?", ["Brisk CO2 effervescence", "No reaction", "Yellow ppt", "Pop sound"], "Brisk CO2 effervescence", "CO3²⁻ + Acid → CO2 brisk effervescence."),
    ("6", "Salt Analysis - KCl", "salt", "#f3e5f5", "KCl flame test colour?", ["Lilac", "Yellow", "Green", "Red"], "Lilac", "K+ gives Lilac flame."),
    ("7", "Acid-Base - HCl + Blue Litmus", "acid", "#ef9a9a", "HCl (pH 1) + Blue Litmus → ?", ["Blue → Red", "Stays Blue", "Turns Pink", "Turns Green"], "Blue → Red", "Acid turns blue litmus red. pH < 7."),
    ("8", "Acid-Base - NaOH + Red Litmus", "acid", "#90caf9", "NaOH (pH 13) + Red Litmus → ?", ["Red → Blue", "Stays Red", "Turns Yellow", "No change"], "Red → Blue", "Base turns red litmus blue. pH > 7."),
    ("9", "Acid-Base - NaOH + Phenolphthalein", "acid", "#f48fb1", "NaOH + Phenolphthalein → ?", ["Pink", "Colorless", "Yellow", "Red"], "Pink", "Phenolphthalein pink in base (>8)."),
    ("10", "Acid-Base - HCl + Methyl Orange", "acid", "#ffab91", "HCl + Methyl Orange → ?", ["Red", "Yellow", "Pink", "Blue"], "Red", "Methyl Orange red in acid."),
    ("11", "Acid-Base - Baking Soda + Turmeric", "acid", "#b71c1c", "Baking Soda (Base) + Turmeric → ?", ["Yellow → Reddish Brown", "Stays Yellow", "Turns Blue", "Turns Pink"], "Yellow → Reddish Brown", "Turmeric reddish-brown in base."),
    ("12", "Acid-Base - Vinegar pH Test", "acid", "#ff7043", "Vinegar pH is?", ["pH 4 - Weak Acid", "pH 13 - Base", "pH 7 - Neutral", "pH 1 - Strong Acid"], "pH 4 - Weak Acid", "Vinegar weak acid, pH ~4."),
    ("13", "Flame Test - Sodium", "flame", "#ffeb3b", "Sodium flame colour?", ["Golden Yellow", "Lilac", "Green", "Brick Red"], "Golden Yellow", "Na+ = Golden Yellow."),
    ("14", "Flame Test - Potassium", "flame", "#ce93d8", "Potassium flame colour?", ["Lilac", "Yellow", "Red", "Green"], "Lilac", "K+ = Lilac."),
    ("15", "Flame Test - Calcium", "flame", "#ff8a65", "Calcium flame colour?", ["Brick Red", "Apple Green", "Yellow", "Blue"], "Brick Red", "Ca2+ = Brick Red."),
    ("16", "Flame Test - Barium", "flame", "#a5d6a7", "Barium flame colour?", ["Apple Green", "Crimson", "Yellow", "Lilac"], "Apple Green", "Ba2+ = Apple Green."),
    ("17", "Flame Test - Strontium", "flame", "#ef5350", "Strontium flame colour?", ["Crimson Red", "Green", "Yellow", "Blue"], "Crimson Red", "Sr2+ = Crimson Red."),
    ("18", "Flame Test - Copper", "flame", "#4dd0e1", "Copper flame colour?", ["Bluish Green", "Yellow", "Red", "White"], "Bluish Green", "Cu2+ = Bluish Green."),
    ("19", "Gas Test - CO2 Lime Water", "gas", "#e0f2f1", "CO2 + Lime water → ?", ["Milky White", "Pink", "No change", "Black"], "Milky White", "Ca(OH)2 + CO2 → CaCO3 milky."),
]
EXP_2PUC = EXP_1PUC + [
    ("20", "Salt Analysis - Pb(NO3)2", "salt", "#fff9c4", "Pb(NO3)2 + KI gives?", ["Yellow PbI2 - Golden Rain", "White ppt", "No ppt", "Black ppt"], "Yellow PbI2 - Golden Rain", "Pb2+ + 2KI → PbI2 Yellow - Golden Rain!"),
    ("21", "Salt Analysis - FeSO4", "salt", "#a5d6a7", "FeSO4 + NaOH gives?", ["Green Fe(OH)2 → Brown", "White ppt", "Blue ppt", "No ppt"], "Green Fe(OH)2 → Brown", "Fe2+ green ppt → brown Fe(OH)3."),
    ("22", "Gas Test - Brown Ring Test", "gas", "#8d6e63", "Brown Ring Test confirms?", ["Nitrate NO3-", "Chloride", "Sulphate", "Carbonate"], "Nitrate NO3-", "NO3- + FeSO4 + conc H2SO4 → Brown Ring."),
]

# HOME
st.markdown("<h1 style='text-align:center; margin-top:20px;'>Chemical Reaction</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;'>Select Your Class</h3>", unsafe_allow_html=True)
if st.session_state.selected_class is None:
    c1, c2 = st.columns(2)
    with c1:
        if st.button("1st PUC - 19 Experiments", use_container_width=True):
            st.session_state.selected_class = "1st PUC"; st.rerun()
    with c2:
        if st.button("2nd PUC - 22 Experiments", use_container_width=True):
            st.session_state.selected_class = "2nd PUC"; st.rerun()
    st.markdown("<p style='text-align:center; color:grey;'>👆 Click 1st PUC or 2nd PUC to see experiment list</p>", unsafe_allow_html=True)
    st.stop()

t1, t2, t3 = st.columns([2,2,1])
t1.markdown(f"**✅ Selected: {st.session_state.selected_class}**")
exps = EXP_1PUC if st.session_state.selected_class == "1st PUC" else EXP_2PUC
t2.markdown(f"🏆 **Score: {st.session_state.score} / {len(exps)}** | ✅ Solved: {len(st.session_state.solved)}")
if t3.button("🔄 Change Class"):
    st.session_state.selected_class = None; st.session_state.current_exp = None; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()

if st.session_state.current_exp is None:
    st.markdown(f"### 📋 {st.session_state.selected_class} - All Experiments - Click One to Play")
    st.progress(len(st.session_state.solved) / len(exps))
    for exp in exps:
        eid, title, typ, col, q, opts, correct, expl = exp
        done = "✅" if eid in st.session_state.solved else f"▶️ Exp {eid}"
        if st.button(f"{done}  {title}", key=f"list_{eid}", use_container_width=True):
            st.session_state.current_exp = eid; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
    st.stop()

exp = next(e for e in exps if e[0] == st.session_state.current_exp)
eid, title, typ, col, q, opts, correct, expl = exp
idx = exps.index(exp)

if st.button("⬅️ Back to All Experiments"):
    st.session_state.current_exp = None; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()

st.markdown(f"### 🎮 Experiment {eid} / {len(exps)} - {title}")
st.progress((idx+1)/len(exps))
st.markdown("**Aim:** Perform manually - Pick props below and add them one by one, like real lab.")

# --- SMALL PROPS TRAY - NO DROPPER ---
st.markdown("#### 🧰 Your Lab Props - Click to Add Manually:")
# Props depend on experiment type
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
        if st.button(prop, key=f"prop_{eid}_{i}", use_container_width=True):
            if prop not in st.session_state.added_props:
                st.session_state.added_props.append(prop)
            st.session_state.reacted = True
            st.rerun()

if st.session_state.added_props:
    st.markdown(f"**Added Props:** {' + '.join(st.session_state.added_props)}")
    if st.button("🗑️ Clear Props / Reset"):
        st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
else:
    st.info("👆 Click props above to add them manually. Example: For NaCl, click Test Tube + AgNO3")

# --- GRAPHICS - CHANGES WHEN YOU ADD PROPS ---
if st.session_state.reacted:
    if typ == "flame":
        flame_map = {"#ffeb3b":"🟡", "#ce93d8":"🟣", "#ff8a65":"🟠", "#a5d6a7":"🟢", "#ef5350":"🔴", "#4dd0e1":"🔵"}
        components.html(lab_scene("#263238", 30, bubbles=0, flame=flame_map.get(col, "🔥"), label=title, status="✅ Flame Glowing - Observe Colour!", props_text=f"Props Used: {' + '.join(st.session_state.added_props)}"), height=500)
    else:
        components.html(lab_scene(col, 58, bubbles=6, label=title, status="✅ Reaction Complete! Observe Colour / Bubbles / PPT!", props_text=f"Props Used: {' + '.join(st.session_state.added_props)}"), height=500)
    st.success("✅ Props Added! Now observe carefully and answer below.")
else:
    components.html(lab_scene("#e3f2fd", 45, bubbles=1, label="Empty Test Tube - Add Props Manually", status="No props added yet - Click props above"), height=500)

st.markdown("#### Step 2: Solve Manually - What did you observe?")
ans = st.radio(q, opts, key=f"ans_{eid}")
if st.button("✅ Check My Answer", type="primary", use_container_width=True):
    if ans == correct:
        st.balloons()
        st.success(f"🎉 Correct! +1 Point | {expl}")
        if eid not in st.session_state.solved:
            st.session_state.solved.add(eid); st.session_state.score += 1
    else:
        st.error(f"❌ Wrong! Try again. Hint: {expl}")

st.divider()
nc1, nc2 = st.columns(2)
with nc1:
    if idx > 0 and st.button("⬅️ Previous Experiment", use_container_width=True):
        st.session_state.current_exp = exps[idx-1][0]; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
with nc2:
    if idx < len(exps)-1 and st.button("Next Experiment ➡️", use_container_width=True, type="primary"):
        st.session_state.current_exp = exps[idx+1][0]; st.session_state.added_props = []; st.session_state.reacted = False; st.rerun()
    elif idx == len(exps)-1:
        st.success(f"🏆 All Done! Final Score: {st.session_state.score} / {len(exps)}")
