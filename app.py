import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Chemical Reaction", layout="wide")

st.markdown("<style>#MainMenu, footer, header {visibility:hidden;} .block-container{padding:0!important; max-width:100%!important;}</style>", unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page='home'
if 'class_selected' not in st.session_state:
    st.session_state.class_selected=None
if 'exp_selected' not in st.session_state:
    st.session_state.exp_selected=None
if 'started' not in st.session_state:
    st.session_state.started=False

DATA={
 "1st PUC":[
  {"id":"1","title":"Salt Analysis - Acid Radical","type":"tube","c1":"#e3f2fd","c2":"#ffffff","ppt":"White Precipitate","rxn":"BaCl2 + Dil. H2SO4 -> BaSO4 + 2HCl","obs":"White precipitate confirms SO4"},
  {"id":"2","title":"Titration - NaOH vs Oxalic Acid","type":"burette","c1":"#f8bbd0","c2":"#fce4ec","ppt":"Pink End Point","rxn":"2NaOH + H2C2O4 -> Na2C2O4 + 2H2O","obs":"Colourless to Light Pink"},
  {"id":"3","title":"Titration - HCl vs Na2CO3","type":"burette","c1":"#fff3e0","c2":"#ffffff","ppt":"End Point","rxn":"2HCl + Na2CO3 -> 2NaCl + H2O + CO2","obs":"Yellow to Pink"},
  {"id":"4","title":"pH - Fruit Juices","type":"ph","c1":"#ff5252","c2":"#ffeb3b","ppt":"pH 2 - Lemon","rxn":"Lemon Juice on pH Paper -> Red","obs":"Lemon pH ~2, Tomato ~4"},
  {"id":"5","title":"Bunsen Burner","type":"flame","c1":"#2196f3","c2":"#ff9800","ppt":"Blue Flame","rxn":"Air Hole Open -> Blue Flame","obs":"Hottest zone - Outer cone"},
  {"id":"6","title":"Equilibrium - Fe3+ + SCN-","type":"tube","c1":"#b71c1c","c2":"#ff8a80","ppt":"Blood Red","rxn":"Fe3+ + SCN- -> [Fe(SCN)]2+","obs":"Blood red colour increases"},
  {"id":"7","title":"Purification by Crystallisation","type":"tube","c1":"#b3e5fc","c2":"#e1f5fe","ppt":"Crystals Formed","rxn":"Impure CuSO4 -> Pure Crystals","obs":"Blue crystals on cooling"},
 ],
 "2nd PUC":[
  {"id":"8","title":"Titration - KMnO4 vs FAS","type":"burette","c1":"#e040fb","c2":"#fce4ec","ppt":"Light Pink","rxn":"MnO4- + 5Fe2+ + 8H+ -> Mn2+ + 5Fe3+ + 4H2O","obs":"Colourless to Light Pink"},
  {"id":"9","title":"Titration - KMnO4 vs Oxalic Acid","type":"burette","c1":"#e040fb","c2":"#ffffff","ppt":"Light Pink","rxn":"2MnO4- + 5C2O4 + 16H+ -> 2Mn2+ + 10CO2 + 8H2O","obs":"Heat 60-70C, Pink persists"},
  {"id":"10","title":"Salt Analysis - Acid + Basic","type":"tube","c1":"#fff9c4","c2":"#ffffff","ppt":"Yellow Precipitate","rxn":"NH4Cl + NaOH -> NH3 + NaCl + H2O","obs":"NH4+ confirmed - NH3 gas"},
  {"id":"11","title":"Functional Group - Aldehyde","type":"tube","c1":"#c0ca33","c2":"#f9fbe7","ppt":"Silver Mirror","rxn":"R-CHO + Tollens -> Silver Mirror","obs":"Silver mirror = Aldehyde"},
  {"id":"12","title":"Kinetics - Na2S2O3 + HCl","type":"tube","c1":"#eeeeee","c2":"#bdbdbd","ppt":"Milky White","rxn":"Na2S2O3 + 2HCl -> 2NaCl + SO2 + S + H2O","obs":"Milky - Sulphur ppt"},
  {"id":"13","title":"Chromatography - Leaf Pigments","type":"ph","c1":"#2e7d32","c2":"#fdd835","ppt":"Green + Yellow Spots","rxn":"Chlorophyll separation - Rf Value","obs":"Green Chlorophyll, Yellow Carotene"},
  {"id":"14","title":"Preparation - Mohrs Salt","type":"tube","c1":"#81d4fa","c2":"#e1f5fe","ppt":"Light Green Crystals","rxn":"FeSO4 + (NH4)2SO4 -> FAS Crystals","obs":"Light green crystals"},
 ]
}

if st.session_state.page=='home':
    st.markdown("<div style='background:#0F2E33; padding:18px 0; text-align:center;'><h1 style='color:white; margin:0; font-size:32px;'>Chemical Reaction</h1></div>", unsafe_allow_html=True)
    st.markdown("<div style='padding:20px; max-width:900px; margin:auto;'><h3 style='color:white; text-align:center;'>Select Your Class</h3></div>", unsafe_allow_html=True)
    c1,c2=st.columns(2)
    with c1:
        if st.button("1st PUC - 19 Experiments", use_container_width=True):
            st.session_state.class_selected="1st PUC"; st.session_state.page='list'; st.rerun()
    with c2:
        if st.button("2nd PUC - 22 Experiments", use_container_width=True):
            st.session_state.class_selected="2nd PUC"; st.session_state.page='list'; st.rerun()

elif st.session_state.page=='list':
    st.markdown(f"<div style='background:#0F2E33; padding:14px; color:white; font-size:22px;'>{st.session_state.class_selected}</div>", unsafe_allow_html=True)
    if st.button("Back to Home"):
        st.session_state.page='home'; st.rerun()
    for exp in DATA[st.session_state.class_selected]:
        if st.button(f"🧪  {exp['title']}", key=exp['id'], use_container_width=True):
            st.session_state.exp_selected=exp; st.session_state.started=False; st.session_state.page='reaction'; st.rerun()

elif st.session_state.page=='reaction':
    exp=st.session_state.exp_selected; started=st.session_state.started
    if exp['type']=='burette':
        app=f"<div style='display:flex; justify-content:center; gap:30px; align-items:flex-end; height:380px;'><div style='width:60px; height:300px; border:3px solid #333; background:{exp['c1']}; border-radius:10px;'></div><div style='width:160px; height:170px; border:4px solid #222; border-bottom-left-radius:60px; border-bottom-right-radius:60px; background:{'#f48fb1' if started else '#fff'}; display:flex; align-items:center; justify-content:center; font-weight:bold;'>{'END POINT PINK' if started else 'FLASK'}</div></div>"
    elif exp['type']=='flame':
        app=f"<div style='text-align:center; height:380px; display:flex; flex-direction:column; justify-content:flex-end; align-items:center;'><div style='width:120px; height:{'180px' if started else '50px'}; background:radial-gradient(circle, #ffeb3b 0%, #2196f3 40%, #0d47a1 100%); border-radius:50%;'></div><div style='width:80px; height:90px; background:#607d8b; border-radius:10px;'></div><div style='color:white; font-weight:bold;'>{'BLUE FLAME' if started else 'BURNER OFF'}</div></div>"
    elif exp['type']=='ph':
        app=f"<div style='display:flex; justify-content:center; gap:20px; align-items:center; height:380px;'><div style='width:200px; height:100px; background:{'#ff5252' if started else '#fff'}; border-radius:10px; display:flex; align-items:center; justify-content:center; font-weight:bold; font-size:20px;'>{'pH 2 - RED' if started else 'pH PAPER'}</div><div style='width:100px; height:140px; background:#fff; border:3px solid #333; border-radius:0 0 20px 20px;'><div style='height:70%; background:#ffeb3b; margin-top:40px;'></div></div></div>"
    else:
        app=f"<div style='display:flex; justify-content:center; align-items:flex-end; height:380px;'><div style='width:140px; height:280px; border:4px solid #222; border-top:none; border-radius:0 0 40px 40px; background:#fff; position:relative; overflow:hidden;'><div style='position:absolute; bottom:0; width:100%; height:65%; background:{exp['c2'] if started else exp['c1']};'></div>{'<div style=\"position:absolute; bottom:10px; left:50%; transform:translateX(-50%); background:white; padding:4px 10px; border-radius:10px; font-size:11px; font-weight:bold;\">'+exp['ppt']+'</div>' if started else ''}</div></div>"
    html=f"<div style='background:#1a2e35; padding:20px; text-align:center;'><div style='color:white; font-size:20px; font-weight:bold;'>{exp['title']}</div><div style='color:#f48fb1; margin:10px;'>{exp['rxn']}</div>{app}<div style='color:white; background:rgba(0,0,0,0.4); padding:12px; border-radius:12px; max-width:600px; margin:20px auto;'>{'<b>Observation:</b> '+exp['obs'] if started else 'Press + Add Chemical to start reaction'}</div></div>"
    components.html(html, height=600)
    col1,col2,col3=st.columns(3)
    with col1:
        if st.button("Back"):
            st.session_state.page='list'; st.rerun()
    with col2:
        if st.button("Add Chemical" if not started else "Reset", type="primary", use_container_width=True):
            st.session_state.started=not started; st.rerun()
    with col3:
        if st.button("Home"):
            st.session_state.page='home'; st.rerun()