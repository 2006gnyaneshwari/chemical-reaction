import streamlit as st
import streamlit.components.v1 as components
import time

st.set_page_config(page_title="Chemical Reaction", page_icon="🧪", layout="wide")

# ============ HOME PAGE - EXACT AS YOUR PHOTO ============
st.markdown("<h1 style='text-align:center; margin-top:20px;'>Chemical Reaction</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center; margin-top:30px;'>Select Your Class</h3>", unsafe_allow_html=True)

# Keep selection in memory
if "selected_class" not in st.session_state:
    st.session_state.selected_class = None

col1, col2 = st.columns(2)
with col1:
    if st.button("1st PUC - 19 Experiments", use_container_width=True, key="puc1"):
        st.session_state.selected_class = "1st PUC"
        st.rerun()
with col2:
    if st.button("2nd PUC - 22 Experiments", use_container_width=True, key="puc2"):
        st.session_state.selected_class = "2nd PUC"
        st.rerun()

# If no class selected yet, show only home page like photo and stop
if st.session_state.selected_class is None:
    st.markdown("<p style='text-align:center; color:grey; margin-top:20px;'>👆 Click 1st PUC or 2nd PUC to start experiments</p>", unsafe_allow_html=True)
    st.stop()

# Show selected class on top + Change button
st.success(f"✅ Selected: **{st.session_state.selected_class}**")
if st.button("🔄 Change Class", key="change"):
    st.session_state.selected_class = None
    st.rerun()

st.divider()

# ============ GRAPHICS + DROPPER ENGINE - FOR ALL EXPERIMENTS ============
def lab_scene(liquid_color="#e3f2fd", liquid_height=45, bubbles=5, dropper_color="#ff5252", show_dropper=True, flame=None, label="Test Tube", status="Press + Add Chemical to start reaction"):
    dropper = ""
    if show_dropper:
        dropper = f"""
        <div style="position:absolute; top:4px; left:50%; transform:translateX(-50%); z-index:10; text-align:center;">
            <div style="font-size:40px; line-height:1;">💧</div>
            <div style="width:6px; height:42px; background:#37474f; margin:-6px auto 0; border-radius:3px;"></div>
            <div style="width:20px; height:28px; background:{dropper_color}; margin:0 auto; border-radius:0 0 10px 10px; border:2px solid #333;"></div>
            <div style="font-size:11px; background:#fff; border:1px solid #333; border-radius:8px; padding:1px 6px; margin-top:2px;"><b>DROPPER</b></div>
            <div style="width:8px; height:8px; background:{dropper_color}; border-radius:50%; margin:4px auto; animation: drop 1.1s infinite;"></div>
        </div>"""
    bubble_html = "".join([f'<div style="position:absolute; left:{15+i*22}px; bottom:15px; width:11px; height:11px; background:rgba(255,255,255,0.95); border-radius:50%; animation: rise 1.8s infinite; animation-delay:{i*0.3}s"></div>' for i in range(bubbles)])
    flame_html = f'<div style="position:absolute; bottom:20px; left:50%; transform:translateX(-50%); font-size:58px; animation: flicker 0.25s infinite; filter: drop-shadow(0 0 25px {flame});">{flame}</div>' if flame else ""
    html = f"""
    <style>
    @keyframes rise {{0%{{bottom:12px; opacity:1}} 100%{{bottom:160px; opacity:0}}}}
    @keyframes flicker {{0%{{transform:translateX(-50%) scale(1)}} 50%{{transform:translateX(-50%) scale(1.18) rotate(2deg)}} 100%{{transform:translateX(-50%) scale(1)}}}}
    @keyframes drop {{0%{{transform:translateY(0); opacity:1}} 100%{{transform:translateY(38px); opacity:0}}}}
    .lab-bg{{display:flex; justify-content:center; background:linear-gradient(180deg,#0f3446 0%,#1a5a7a 55%,#2a8fb5 100%); border-radius:20px; padding:18px 10px 10px; position:relative; min-height:360px;}}
    .tube{{width:165px; height:260px; border:4px solid #fff; border-top:none; border-radius:0 0 38px 38px; background:rgba(255,255,255,0.92); position:relative; overflow:hidden; margin-top:72px; box-shadow:0 10px 25px rgba(0,0,0,0.3);}}
    .liquid{{position:absolute; bottom:0; width:100%; border-radius:0 0 34px 34px; transition:1s;}}
    </style>
    <div class="lab-bg">{dropper}
      <div class="tube"><div class="liquid" style="height:{liquid_height}%; background:{liquid_color}">{bubble_html}</div>{flame_html}</div>
    </div>
    <div style="background:#102a3a; color:white; text-align:center; padding:10px; border-radius:12px; margin-top:10px;"><b>{status}</b></div>
    <center><b style="margin-top:8px; display:block;">{label}</b></center>"""
    return html

# ============ EXPERIMENTS BY CLASS ============
if st.session_state.selected_class == "1st PUC":
    st.markdown("### 📘 1st PUC - 19 Experiments")
    tab1, tab2, tab3 = st.tabs(["🧂 SALT ANALYSIS (1st PUC)", "🧪 ACID-BASE", "🔥 FLAME TEST"])
else:
    st.markdown("### 📙 2nd PUC - 22 Experiments")
    tab1, tab2, tab3, tab4 = st.tabs(["🧂 SALT ANALYSIS (2nd PUC)", "🧪 ACID-BASE", "🔥 FLAME TEST", "💨 GAS & CONFIRMATORY"])

with tab1:
    st.subheader(f"Salt Analysis - {st.session_state.selected_class} - Systematic Analysis")
    st.info("Step 1: Physical → Step 2: Dry Heating → Step 3: Flame → Step 4: Anion → Step 5: Cation → Step 6: Confirm")
    c1, c2 = st.columns(2)
    with c1:
        if st.session_state.selected_class == "1st PUC":
            salt_list = ["NaCl - Common Salt", "CuSO4 - Blue Salt", "CaCO3 - Chalk", "NH4Cl - Ammonium Chloride", "Na2CO3 - Washing Soda", "KCl - Potassium Chloride"]
        else:
            salt_list = ["NaCl - Common Salt", "CuSO4 - Blue Salt", "Pb(NO3)2 - Lead Nitrate", "CaCO3 - Chalk", "NH4Cl - Ammonium Chloride", "FeSO4 - Green Vitriol", "BaCl2 - Barium Chloride", "Na2CO3 - Washing Soda", "Al2(SO4)3 - Alum"]
        salt = st.selectbox("Select Unknown Salt", salt_list)
        details = {
            "NaCl - Common Salt": ("Cl⁻", "Na⁺", "#e1f5fe", "White AgCl ppt, soluble in NH4OH", "Golden yellow flame"),
            "CuSO4 - Blue Salt": ("SO4²⁻", "Cu²⁺", "#03a9f4", "White BaSO4 ppt", "Deep blue with NH4OH, black CuO"),
            "Pb(NO3)2 - Lead Nitrate": ("NO3⁻", "Pb²⁺", "#fff9c4", "Brown ring test +ve", "Yellow PbI2 with KI - Golden Rain!"),
            "CaCO3 - Chalk": ("CO3²⁻", "Ca²⁺", "#f5f5f5", "CO2 effervescence, lime water milky", "Brick red flame"),
            "NH4Cl - Ammonium Chloride": ("Cl⁻", "NH4⁺", "#eeeeee", "White AgCl ppt", "NH3 gas with NaOH - pungent"),
            "FeSO4 - Green Vitriol": ("SO4²⁻", "Fe²⁺", "#a5d6a7", "BaCl2 white ppt", "Green Fe(OH)2 → brown Fe(OH)3"),
            "BaCl2 - Barium Chloride": ("Cl⁻", "Ba²⁺", "#e8f5e9", "White AgCl", "Apple Green flame"),
            "Na2CO3 - Washing Soda": ("CO3²⁻", "Na⁺", "#ffffff", "Brisk CO2 with acid", "Yellow flame"),
            "KCl - Potassium Chloride": ("Cl⁻", "K⁺", "#f3e5f5", "White AgCl ppt", "Lilac flame"),
            "Al2(SO4)3 - Alum": ("SO4²⁻", "Al³⁺", "#e0f7fa", "White BaSO4 ppt", "White gelatinous Al(OH)3"),
        }
        anion, cation, col, anion_conf, cation_conf = details[salt]
        st.markdown(f"**Anion:** `{anion}` | **Cation:** `{cation}`")
        if st.button("🔬 START FULL ANALYSIS", type="primary", use_container_width=True, key="salt"):
            with st.status("Performing 6-step analysis... Dropper adding reagents...", expanded=True) as s:
                st.write("1️⃣ Physical: Noting color, smell...")
                time.sleep(0.4)
                st.write(f"2️⃣ Dry Heating: {cation} shows residue...")
                time.sleep(0.4)
                st.write(f"3️⃣ Flame Test: {cation_conf}")
                time.sleep(0.4)
                st.write(f"4️⃣ Anion Test: {anion_conf}")
                time.sleep(0.4)
                st.write(f"5️⃣ Confirmatory: {anion} & {cation} confirmed!")
                s.update(label="Analysis Complete! ✅", state="complete")
            components.html(lab_scene(col, 62, bubbles=6, dropper_color="#ff5252", label=f"{salt} - {anion} / {cation}", status=f"✅ RESULT: {salt} CONFIRMED"), height=470)
            st.balloons()
            st.success(f"**RESULT: {salt} CONFIRMED**\n\nAnion: {anion} - {anion_conf}\n\nCation: {cation} - {cation_conf}")
    with c2:
        components.html(lab_scene(details[salt][2], 45, bubbles=3, label=f"Test Tube - {salt}", status="Press START FULL ANALYSIS - Dropper will add reagent"), height=470)
        st.markdown("#### 📋 Salt Analysis Chart (For Viva)")
        st.table({"Test": ["Dry Heat", "Flame", "Dil HCl", "BaCl2", "AgNO3", "NaOH"], "Observation": ["Colored residue", "Characteristic flame", "CO2 if carbonate", "White BaSO4 if sulphate", "White AgCl if chloride", "Colored ppt of cation"]})

with tab2:
    st.subheader(f"Acid-Base Tests - {st.session_state.selected_class} - pH & Indicators")
    cc1, cc2 = st.columns(2)
    with cc1:
        sol = st.selectbox("Select Solution", ["HCl - Strong Acid (pH 1)", "NaOH - Strong Base (pH 13)", "Vinegar - Weak Acid (pH 4)", "Baking Soda - Weak Base (pH 8)", "Lemon (pH 2)", "NaCl - Neutral (pH 7)", "Water (pH 7)"])
        ind = st.selectbox("Select Indicator", ["Blue Litmus", "Red Litmus", "Phenolphthalein", "Methyl Orange", "pH Paper", "Turmeric (Haldi)"])
        ph_map = {"HCl - Strong Acid (pH 1)":1, "NaOH - Strong Base (pH 13)":13, "Vinegar - Weak Acid (pH 4)":4, "Baking Soda - Weak Base (pH 8)":8, "Lemon (pH 2)":2, "NaCl - Neutral (pH 7)":7, "Water (pH 7)":7}
        ph = ph_map[sol]
        if ind=="Blue Litmus": col, res = ("#ef9a9a" if ph<7 else "#90caf9", "Blue→Red (Acid)" if ph<7 else "Stays Blue (Base)")
        elif ind=="Red Litmus": col, res = ("#90caf9" if ph>7 else "#ef9a9a", "Red→Blue (Base)" if ph>7 else "Stays Red (Acid)")
        elif ind=="Phenolphthalein": col, res = ("#f48fb1" if ph>8 else "#ffffff", "Pink in Base (>8)" if ph>8 else "Colorless in Acid")
        elif ind=="Methyl Orange": col, res = ("#ffab91" if ph<3.1 else "#fff176" if ph>4.4 else "#ffcc80", "Red (<3.1) → Orange → Yellow (>4.4)")
        elif ind=="Turmeric (Haldi)": col, res = ("#b71c1c" if ph>8 else "#ffeb3b", "Yellow→Reddish Brown in Base" if ph>8 else "Stays Yellow in Acid")
        else: col, res = ("#ef5350" if ph<=2 else "#ff7043" if ph<=4 else "#ffca28" if ph<=6 else "#66bb6a" if ph==7 else "#29b6f6", f"pH {ph} Colour")
        if st.button("🧪 TEST WITH DROPPER", type="primary", use_container_width=True, key="ab"):
            with st.spinner("Dropper adding indicator..."):
                time.sleep(0.7)
            components.html(lab_scene(col, 58, bubbles=5, dropper_color="#ab47bc", label=f"{ind} → {res} | pH {ph}", status=f"✅ {res} | pH = {ph}"), height=470)
            if ph<7: st.error(f"**ACIDIC** - {res} | pH={ph}")
            elif ph>7: st.success(f"**BASIC** - {res} | pH={ph}")
            else: st.info(f"**NEUTRAL** - {res} | pH={ph}")
    with cc2:
        components.html(lab_scene("#e1bee7", 45, bubbles=2, dropper_color="#ab47bc", label="Indicator Test Tube - Dropper Ready", status="Select solution + indicator → Click TEST"), height=470)
        st.table({"Indicator": ["Phenolphthalein", "Methyl Orange", "Litmus", "Turmeric"], "Acid": ["Colorless", "Red", "Red", "Yellow"], "Base": ["Pink", "Yellow", "Blue", "Brown-Red"]})

with tab3:
    st.subheader(f"Flame Test - {st.session_state.selected_class} - Identify Metal by Flame Color")
    f1, f2 = st.columns(2)
    with f1:
        metal = st.selectbox("Select Metal Salt", ["Sodium (NaCl) - Golden Yellow", "Potassium (KCl) - Lilac Purple", "Calcium (CaCl2) - Brick Red", "Barium (BaCl2) - Apple Green", "Strontium (SrCl2) - Crimson Red", "Copper (CuSO4) - Bluish Green", "Lead (Pb) - Pale White"])
        flame_data = {
            "Sodium (NaCl) - Golden Yellow": ("🟡", "Golden Yellow Flame - Na+ Confirmed - Persistent"),
            "Potassium (KCl) - Lilac Purple": ("🟣", "Lilac / Light Violet - K+ Confirmed (Blue Glass)"),
            "Calcium (CaCl2) - Brick Red": ("🟠", "Brick Red Flame - Ca2+ Confirmed"),
            "Barium (BaCl2) - Apple Green": ("🟢", "Apple Green / Grassy Green - Ba2+ Confirmed"),
            "Strontium (SrCl2) - Crimson Red": ("🔴", "Crimson Red - Sr2+ - Fireworks Red"),
            "Copper (CuSO4) - Bluish Green": ("🔵", "Bluish Green with HCl - Cu2+ Confirmed"),
            "Lead (Pb) - Pale White": ("⚪", "Pale Bluish White - Pb2+"),
        }
        if st.button("🔥 PERFORM FLAME TEST", type="primary", use_container_width=True, key="flame"):
            emoji, name = flame_data[metal]
            components.html(lab_scene("#263238", 30, bubbles=0, show_dropper=False, flame=emoji, label=name, status=f"🔥 {name}"), height=470)
            st.balloons()
            st.success(f"**{metal} → {name}**")
    with f2:
        components.html(lab_scene("#263238", 28, bubbles=0, show_dropper=False, flame="🔥", label="Platinum Wire + Bunsen Flame", status="Select metal → Click PERFORM FLAME TEST"), height=470)
        st.markdown("#### 🔥 Flame Colors Chart (Must for Viva)")
        st.table({"Ion": ["Na+", "K+", "Ca2+", "Ba2+", "Sr2+", "Cu2+"], "Flame Color": ["Golden Yellow", "Lilac", "Brick Red", "Apple Green", "Crimson Red", "Bluish Green"]})

if st.session_state.selected_class == "2nd PUC":
    with tab4:
        st.subheader("Gas Evolution & Confirmatory Tests - 2nd PUC")
        g1, g2 = st.columns(2)
        with g1:
            gas = st.selectbox("Select Gas Test", ["CO2 - Lime Water Milky Test", "H2 - Pop Test (Acid+Metal)", "NH3 - Pungent, Red Litmus Blue", "O2 - Glowing Splint Reignites", "Cl2 - Bleaches Moist Litmus", "Brown Ring - For Nitrate NO3-", "BaCl2 Test - For Sulphate SO4²⁻", "AgNO3 Test - For Chloride Cl-"])
            if st.button("💨 PERFORM GAS TEST WITH DROPPER", type="primary", use_container_width=True, key="gas"):
                with st.spinner("Dropper adding reagent... Gas evolving..."):
                    time.sleep(0.7)
                if "CO2" in gas:
                    components.html(lab_scene("#e0f2f1", 62, bubbles=7, dropper_color="#00897b", label="Lime Water Turns MILKY - CO2 Confirmed!", status="✅ Ca(OH)2 + CO2 → CaCO3 ↓ MILKY"), height=470)
                    st.success("Ca(OH)2 + CO2 → CaCO3↓ (milky) | Excess CO2 → Clear (Ca(HCO3)2) | CONFIRMS CO3²⁻")
                elif "H2" in gas:
                    components.html(lab_scene("#fff3e0", 55, bubbles=9, dropper_color="#ffa000", label="POP Sound! H2 Confirmed!", status="✅ Zn + 2HCl → ZnCl2 + H2 ↑ | POP!"), height=470)
                    st.success("Zn + 2HCl → ZnCl2 + H2↑ | H2 + flame → POP! | CONFIRMS ACID + METAL")
                elif "NH3" in gas:
                    components.html(lab_scene("#f3e5f5", 55, bubbles=4, dropper_color="#8e24aa", label="NH3 - Pungent - Red Litmus→Blue", status="✅ NH3 Confirmed - NH4+ Present"), height=470)
                    st.success("NH4Cl + NaOH → NH3↑ (pungent) + H2O | Turns red litmus blue | CONFIRMS NH4+")
                elif "Brown Ring" in gas:
                    components.html(lab_scene("#8d6e63", 42, bubbles=0, dropper_color="#5d4037", label="Brown Ring at Junction - NO3- Confirmed!", status="✅ Brown Ring - Nitrate Confirmed!"), height=470)
                    st.success("NO3- + FeSO4 + conc H2SO4 → Brown ring [Fe(NO)(H2O)5]SO4 | CONFIRMS NITRATE")
                elif "BaCl2" in gas:
                    components.html(lab_scene("#ffffff", 50, bubbles=5, dropper_color="#3949ab", label="White ppt BaSO4 - Sulphate Confirmed!", status="✅ BaCl2 + SO4²⁻ → BaSO4 ↓ WHITE"), height=470)
                    st.success("BaCl2 + SO4²⁻ → BaSO4 White ppt (insoluble in acid) | CONFIRMS SULPHATE")
                elif "AgNO3" in gas:
                    components.html(lab_scene("#f5f5f5", 50, bubbles=5, dropper_color="#757575", label="White ppt AgCl - Chloride Confirmed!", status="✅ AgNO3 + Cl⁻ → AgCl ↓ WHITE"), height=470)
                    st.success("AgNO3 + Cl⁻ → AgCl White ppt (soluble in NH4OH) | CONFIRMS CHLORIDE")
                else:
                    components.html(lab_scene("#e1f5fe", 55, bubbles=6, dropper_color="#0288d1", label=f"{gas} - Positive! ✅", status=f"✅ {gas} - Positive!"), height=470)
                    st.success(f"{gas} - Positive Test! ✅")
        with g2:
            components.html(lab_scene("#e3f2fd", 45, bubbles=3, dropper_color="#0288d1", label="Gas Test Tube - Dropper Ready", status="Select gas test → Click PERFORM - Watch bubbles"), height=470)
            st.info("**Other Confirmatory:**\n- **AgNO3 (Cl-):** White AgCl ppt\n- **BaCl2 (SO4²⁻):** White BaSO4 ppt\n- **KI (Pb²⁺):** Yellow PbI2 - Golden Rain")

st.divider()
st.markdown("<center><b>Chemical Reaction</b> | 1st PUC - 19 Experiments | 2nd PUC - 22 Experiments | Dropper + Bubbles + Flame Glow in EVERY Test</center>", unsafe_allow_html=True)
