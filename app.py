import streamlit as st
import streamlit.components.v1 as components
import time

st.set_page_config(page_title="ChemVerse - A Virtual Lab", page_icon="🧪", layout="wide")
st.markdown("<h1 style='text-align:center'>🧪 ChemVerse - A Virtual Lab</h1>", unsafe_allow_html=True)
st.caption("Salt Analysis | Acid-Base | Flame Test | With Dropper + Real Graphics")

# --- GRAPHICS + DROPPER ENGINE ---
def lab_scene(liquid_color="#e3f2fd", liquid_height=45, bubbles=5, dropper_color="#ff5252", show_dropper=True, flame=None, label="Test Tube", status="Press + Add Chemical to start reaction"):
    dropper = ""
    if show_dropper:
        dropper = f"""
        <div style="position:absolute; top:5px; left:50%; transform:translateX(-50%); z-index:10; text-align:center;">
            <div style="font-size:42px; transform:rotate(180deg);">💧</div>
            <div style="width:6px; height:45px; background:#37474f; margin:-8px auto 0; border-radius:3px;"></div>
            <div style="width:18px; height:28px; background:{dropper_color}; margin:0 auto; border-radius:0 0 10px 10px; border:2px solid #333;"></div>
            <div style="font-size:11px; background:#fff; border:1px solid #333; border-radius:8px; padding:1px 5px; margin-top:2px;"><b>DROPPER</b></div>
            <div style="width:8px; height:8px; background:{dropper_color}; border-radius:50%; margin:4px auto; animation: drop 1.2s infinite;"></div>
        </div>
        """
    bubble_html = "".join([f'<div style="position:absolute; left:{15+i*22}px; bottom:15px; width:11px; height:11px; background:rgba(255,255,255,0.95); border-radius:50%; animation: rise 1.8s infinite; animation-delay:{i*0.3}s"></div>' for i in range(bubbles)])
    flame_html = f'<div style="position:absolute; bottom:18px; left:50%; transform:translateX(-50%); font-size:58px; animation: flicker 0.25s infinite; filter: drop-shadow(0 0 22px {flame});">{flame}</div>' if flame else ""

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
      <div class="tube">
        <div class="liquid" style="height:{liquid_height}%; background:{liquid_color}">{bubble_html}</div>
        {flame_html}
      </div>
    </div>
    <div style="background:#102a3a; color:white; text-align:center; padding:10px; border-radius:12px; margin-top:10px;"><b>{status}</b></div>
    <center><b style="margin-top:8px; display:block;">{label}</b></center>
    """
    return html

# --- TABS ---
tab1, tab2, tab3 = st.tabs(["🧂 SALT ANALYSIS", "🧪 ACID-BASE", "🔥 FLAME TEST"])

with tab1:
    st.subheader("Salt Analysis - Acid Radical")
    st.markdown("**BaCl2 + Dil. H2SO4 -> BaSO4 + 2HCl**")
    c1, c2 = st.columns([1,1])
    with c1:
        test = st.selectbox("Select Test", ["BaCl2 Test - Sulphate (White ppt)", "AgNO3 Test - Chloride (White ppt)", "Carbonate Test - CO2 (Milky)", "Brown Ring - Nitrate"])
        if test.startswith("BaCl2"):
            col, h, lab, res = "#ffffff", 48, "White ppt BaSO4 - Sulphate Confirmed!", "BaCl2 + SO4²⁻ → BaSO4 ↓ WHITE PPT (insoluble in acid)"
        elif test.startswith("AgNO3"):
            col, h, lab, res = "#f5f5f5", 48, "White ppt AgCl - Chloride Confirmed!", "AgNO3 + Cl⁻ → AgCl ↓ WHITE PPT (soluble in NH4OH)"
        elif test.startswith("Carbonate"):
            col, h, lab, res = "#e0f2f1", 62, "Lime water MILKY - Carbonate Confirmed!", "Ca(OH)2 + CO2 → CaCO3 ↓ MILKY"
        else:
            col, h, lab, res = "#8d6e63", 42, "Brown Ring at junction - Nitrate Confirmed!", "FeSO4 + conc H2SO4 → Brown Ring [Fe(NO)]SO4"
        if st.button("➕ Add Chemical", type="primary", use_container_width=True, key="salt"):
            with st.spinner("Dropper adding chemical..."):
                time.sleep(0.8)
            components.html(lab_scene(col, h, bubbles=6, dropper_color="#ff5252", label=lab, status="✅ Reaction Complete! " + lab), height=450)
            st.success(res)
            st.balloons()
    with c2:
        components.html(lab_scene("#e3f2fd", 45, bubbles=2, label="Test Tube - Add Chemical via Dropper", status="Press + Add Chemical to start reaction"), height=450)
        st.info("**How to use Dropper:** Click Add Chemical → Dropper drops fall → Liquid changes + Bubbles + White ppt appears")

with tab2:
    st.subheader("Acid-Base - Indicator Test")
    sol = st.selectbox("Solution", ["HCl - pH 1 (Acid)", "NaOH - pH 13 (Base)", "Vinegar - pH 4", "NaCl - pH 7 Neutral"])
    ind = st.selectbox("Indicator", ["Blue Litmus", "Red Litmus", "Phenolphthalein", "Methyl Orange"])
    ph = 1 if "pH 1" in sol else 13 if "pH 13" in sol else 4 if "pH 4" in sol else 7
    if ind == "Blue Litmus": col, res = ("#ef9a9a" if ph<7 else "#90caf9", "Blue → Red (Acid)" if ph<7 else "Stays Blue")
    elif ind == "Red Litmus": col, res = ("#90caf9" if ph>7 else "#ef9a9a", "Red → Blue (Base)" if ph>7 else "Stays Red")
    elif ind == "Phenolphthalein": col, res = ("#f48fb1" if ph>8 else "#ffffff", "Pink in Base" if ph>8 else "Colorless in Acid")
    else: col, res = ("#ffab91" if ph<4 else "#fff176", "Red in Acid" if ph<4 else "Yellow in Base")
    if st.button("🧪 TEST WITH DROPPER", type="primary", key="ab"):
        components.html(lab_scene(col, 55, bubbles=5, dropper_color="#ab47bc", label=f"{ind} → {res} | pH {ph}", status=f"Result: {res}"), height=450)
        st.success(f"{sol} + {ind} → {res} | pH = {ph}")

with tab3:
    st.subheader("Flame Test - Real Glowing Flames")
    metal = st.selectbox("Metal Salt", ["Sodium - Golden Yellow", "Potassium - Lilac", "Calcium - Brick Red", "Barium - Apple Green", "Strontium - Crimson Red", "Copper - Bluish Green"])
    flame_map = {"Sodium - Golden Yellow": ("🟡", "#ffeb3b"), "Potassium - Lilac": ("🟣", "#ce93d8"), "Calcium - Brick Red": ("🟠", "#ff8a65"), "Barium - Apple Green": ("🟢", "#a5d6a7"), "Strontium - Crimson Red": ("🔴", "#ef5350"), "Copper - Bluish Green": ("🔵", "#4dd0e1")}
    if st.button("🔥 PERFORM FLAME TEST", type="primary", key="flame"):
        em, glow = flame_map[metal]
        components.html(lab_scene("#263238", 30, bubbles=0, show_dropper=False, flame=em, label=f"{metal} Flame", status=f"🔥 {metal} Confirmed!"), height=450)
        st.success(f"**{metal} Flame Confirmed!**")
        st.balloons()

st.divider()
st.markdown("<center><b>ChemVerse</b> | Dropper + Bubbles + Flame Glow + Real Color Change</center>", unsafe_allow_html=True)
