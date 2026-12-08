def lab_scene(liquid_color="#e3f2fd", liquid_height=45, bubbles=2, flame=None, label="", status="", props_text=""):
    # Make pale colours VIVID so they are visible in beaker
    vivid_map = {
        "#e1f5fe": "#29b6f6", "#e3f2fd": "#29b6f6", "#eeeeee": "#bdbdbd",
        "#ffffff": "#ffeb3b", "#f5f5f5": "#fff59d", "#fff9c4": "#ffee58",
        "#e8f5e9": "#66bb6a", "#f3e5f5": "#ce93d8", "#e0f2f1": "#80cbc4",
        "#fff3e0": "#ffb74d", "#e1bee7": "#ba68c8"
    }
    show_color = vivid_map.get(liquid_color, liquid_color)
    bubbles_h = "".join([f'<div style="position:absolute; left:{15+i*22}px; bottom:15px; width:12px; height:12px; background:#fff; border:1px solid #333; border-radius:50%; animation: rise 1.8s infinite; animation-delay:{i*0.3}s"></div>' for i in range(bubbles)])
    flame_h = f'<div style="position:absolute; bottom:15px; left:50%; transform:translateX(-50%); font-size:50px; animation: flicker 0.25s infinite; filter: drop-shadow(0 0 25px {flame});">{flame}</div>' if flame else ""
    return f"""<style>
    @keyframes rise{{0%{{bottom:12px; opacity:1}} 100%{{bottom:140px; opacity:0}}}} 
    @keyframes flicker{{0%{{transform:translateX(-50%) scale(1)}} 50%{{transform:translateX(-50%) scale(1.18)}} 100%{{transform:translateX(-50%) scale(1)}}}} 
    .lab-bg{{display:flex; justify-content:center; background:#0a2a3a; border-radius:20px; padding:15px; position:relative; height:300px; overflow:hidden; border:3px solid #00acc1;}}
    .tube{{width:160px; height:230px; border:5px solid #ffffff; border-top:none; border-radius:0 0 36px 36px; background:rgba(255,255,255,0.08); position:relative; overflow:hidden; margin-top:20px; box-shadow:0 0 20px rgba(255,255,255,0.2);}}
    .liquid{{position:absolute; bottom:0; width:100%; border-top:3px solid rgba(0,0,0,0.3);}}
    .liquid-label{{position:absolute; top:8px; left:0; width:100%; text-align:center; font-weight:bold; font-size:13px; color:#fff; background:rgba(0,0,0,0.45); padding:2px;}}
    </style>
    <div class="lab-bg"><div class="tube">
      <div class="liquid" style="height:{liquid_height}%; background:{show_color};">{bubbles_h}<div class="liquid-label">{show_color}</div></div>{flame_h}
    </div></div>
    <div style="background:#102a3a; color:white; text-align:center; padding:8px; border-radius:10px; margin-top:8px; border:1px solid #fff;"><b>{status}</b></div>
    <center><b>{label}</b><br><small>{props_text}</small><br><b style="color:{show_color};">⬆️ Liquid Colour: {show_color}</b></center>"""
