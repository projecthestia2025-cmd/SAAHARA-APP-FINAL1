"""SAHAARA: self-contained public Streamlit deployment.

Run: streamlit run streamlit_app.py
This is the latest Waves + Comfort Corner release. It includes the original
Qwen chatbot, 33-question ADOSS assessment, DistilBERT reflection prototype,
all themes, grounding, check-ins, animated waves, mini games, video-link
input and background music controls. Only runtime source is included; no
private notebook outputs, tunnel URLs, or actual student records are bundled.
The original uploaded notebooks are not modified.

This is a research/demo website, not a clinically validated assessment tool.
A GPU-capable host is recommended for the unchanged 3B chatbot.
"""

# -------------------------------------------------------------------
# Original notebook runtime source, embedded so no old app.py can be selected.
# -------------------------------------------------------------------
ORIGINAL_SOURCE = {
    ('Untitled1.ipynb', 1): (
        '# ============================================================\n'
        '# SAHAARA — WEBSITE INTERFACE\n'
        '# Updated interface | Improved theme contrast and animations\n'
        '# ============================================================\n'
        '\n'
        'from datetime import datetime\n'
        'from pathlib import Path\n'
        'import random\n'
        'import streamlit as st\n'
        'import streamlit.components.v1 as components\n'
        '\n'
        '# -------------------- PAGE SETTINGS --------------------\n'
        '\n'
        'st.set_page_config(\n'
        '    page_title="SAHAARA | Student Wellbeing",\n'
        '    page_icon="🌿",\n'
        '    layout="wide",\n'
        '    initial_sidebar_state="expanded"\n'
        ')\n'
        '\n'
        '# -------------------- SESSION STATE --------------------\n'
        '\n'
        'defaults = {\n'
        '    "theme": "Navy & Mauve",\n'
        '    "mode": "Light",\n'
        '    "page": "Home",\n'
        '    "checkins": [],\n'
        '    "comfort_quote": "You don\'t have to finish everything tonight.",\n'
        '    "chatbot_placeholder_open": False\n'
        '}\n'
        '\n'
        'for key, value in defaults.items():\n'
        '    if key not in st.session_state:\n'
        '        st.session_state[key] = value\n'
        '\n'
        '# -------------------- THEMES --------------------\n'
        '\n'
        'themes = {\n'
        '    "Navy & Mauve": {\n'
        '        "light": ["#F4F2F8", "#FFFFFF", "#34304F", "#81769E", "#E9E3F1", "#29263D"],\n'
        '        "dark":  ["#171725", "#242337", "#F1EDF8", "#B8A9D2", "#353149", "#FFFFFF"]\n'
        '    },\n'
        '    "Forest": {\n'
        '        "light": ["#F0F5F0", "#FFFFFF", "#294B3B", "#638B70", "#E1EDE3", "#203B2E"],\n'
        '        "dark":  ["#17231C", "#223329", "#EAF4EB", "#9CC6A5", "#304638", "#FFFFFF"]\n'
        '    },\n'
        '    "Lavender": {\n'
        '        "light": ["#F5F1FA", "#FFFFFF", "#51416D", "#9A83BC", "#EDE5F6", "#392D4D"],\n'
        '        "dark":  ["#211A2B", "#30263D", "#F4EDFF", "#C4A9E8", "#443451", "#FFFFFF"]\n'
        '    },\n'
        '    "Rose": {\n'
        '        "light": ["#FAF1F2", "#FFFFFF", "#673F4B", "#B77D8B", "#F3E2E6", "#4B3039"],\n'
        '        "dark":  ["#281C22", "#38262E", "#FBEFF2", "#D99AA9", "#51343F", "#FFFFFF"]\n'
        '    }\n'
        '}\n'
        '\n'
        'bg, card, text, accent, soft, heading = themes[\n'
        '    st.session_state.theme\n'
        ']["light" if st.session_state.mode == "Light" else "dark"]\n'
        '\n'
        '# Best-effort config.toml sync (takes effect on server restart)\n'
        'config_dir = Path.home() / ".streamlit"\n'
        'config_dir.mkdir(parents=True, exist_ok=True)\n'
        'config_path = config_dir / "config.toml"\n'
        'desired_base = "light" if st.session_state.mode == "Light" else "dark"\n'
        'desired_cfg = (\n'
        '    f\'[theme]\\nbase = "{desired_base}"\\nbackgroundColor = "{bg}"\\n\'\n'
        '    f\'secondaryBackgroundColor = "{card}"\\ntextColor = "{text}"\\n\'\n'
        ')\n'
        'if not config_path.exists() or config_path.read_text() != desired_cfg:\n'
        '    config_path.write_text(desired_cfg)\n'
        '\n'
        '# High-contrast button colours\n'
        'if st.session_state.mode == "Light":\n'
        '    button_bg = heading\n'
        '    button_text = "#FFFFFF"\n'
        'else:\n'
        '    button_bg = accent\n'
        '    button_text = bg\n'
        '\n'
        '# Rose-gold selectbox palette (light vs dark)\n'
        'if st.session_state.mode == "Light":\n'
        '    dd_bg = "#F4D8D2"\n'
        '    dd_grad = "linear-gradient(135deg, #F7E3DE, #EBC4BC)"\n'
        '    dd_border = "#C98A7E"\n'
        '    dd_text = "#3D2426"\n'
        '    dd_icon = "#6E3F44"\n'
        '    dd_menu_bg = "#F9EAE6"\n'
        '    dd_menu_hover = "#EBC4BC"\n'
        'else:\n'
        '    dd_bg = "#4A333A"\n'
        '    dd_grad = "linear-gradient(135deg, #563B43, #3E2A31)"\n'
        '    dd_border = "#C48E96"\n'
        '    dd_text = "#FBEFF2"\n'
        '    dd_icon = "#F2C6CE"\n'
        '    dd_menu_bg = "#3A272E"\n'
        '    dd_menu_hover = "#583C46"\n'
        '\n'
        'color_scheme = "light" if st.session_state.mode == "Light" else "dark"\n'
        '\n'
        '# -------------------- GLOBAL CSS --------------------\n'
        '\n'
        'st.markdown(f"""\n'
        '<style>\n'
        "@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');\n"
        '\n'
        ':root {{\n'
        '    --bg: {bg};\n'
        '    --card: {card};\n'
        '    --text: {text};\n'
        '    --accent: {accent};\n'
        '    --soft: {soft};\n'
        '    --heading: {heading};\n'
        '    --button-bg: {button_bg};\n'
        '    --button-text: {button_text};\n'
        '}}\n'
        '\n'
        'html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{\n'
        '    background: var(--bg) !important;\n'
        '    background-color: var(--bg) !important;\n'
        '    color: var(--text) !important;\n'
        "    font-family: 'DM Sans', sans-serif;\n"
        '    color-scheme: {color_scheme};\n'
        '}}\n'
        '\n'
        '[data-testid="stSidebar"], [data-testid="stSidebar"] > div {{\n'
        '    background: var(--card) !important;\n'
        '    background-color: var(--card) !important;\n'
        '    border-right: 1px solid var(--soft);\n'
        '}}\n'
        '\n'
        '[data-testid="stSidebar"] * {{\n'
        '    color: var(--text);\n'
        '}}\n'
        '\n'
        'h1, h2, h3 {{\n'
        "    font-family: 'Playfair Display', serif !important;\n"
        '    color: var(--heading) !important;\n'
        '}}\n'
        '\n'
        'p, label, span, li {{\n'
        '    color: var(--text);\n'
        '}}\n'
        '\n'
        '[data-testid="stMarkdownContainer"] p {{\n'
        '    color: var(--text);\n'
        '}}\n'
        '\n'
        '.block-container {{\n'
        '    padding-top: 2rem;\n'
        '    padding-bottom: 5.5rem;\n'
        '    max-width: 1250px;\n'
        '}}\n'
        '\n'
        '/* HIGH-CONTRAST BUTTONS */\n'
        '.stButton > button,\n'
        '.stFormSubmitButton > button {{\n'
        '    background: var(--button-bg) !important;\n'
        '    color: var(--button-text) !important;\n'
        '    border: 1px solid var(--button-bg) !important;\n'
        '    border-radius: 12px;\n'
        '    padding: 0.55rem 1.2rem;\n'
        '    font-weight: 600;\n'
        '    transition: filter 0.2s ease, transform 0.2s ease;\n'
        '}}\n'
        '\n'
        '.stButton > button *,\n'
        '.stFormSubmitButton > button * {{\n'
        '    color: var(--button-text) !important;\n'
        '}}\n'
        '\n'
        '.stButton > button:hover,\n'
        '.stFormSubmitButton > button:hover {{\n'
        '    filter: brightness(1.12);\n'
        '    transform: translateY(-1px);\n'
        '}}\n'
        '\n'
        '.stButton > button:disabled {{\n'
        '    opacity: 0.55;\n'
        '    cursor: not-allowed;\n'
        '}}\n'
        '\n'
        '/* INPUTS */\n'
        '.stSelectbox label,\n'
        '.stRadio label,\n'
        '.stTextInput label,\n'
        '.stTextArea label,\n'
        '.stSlider label,\n'
        '.stSelectSlider label,\n'
        '.stMultiSelect label {{\n'
        '    color: var(--text) !important;\n'
        '}}\n'
        '\n'
        '.stTextInput input,\n'
        '.stTextArea textarea,\n'
        '[data-baseweb="input"] input,\n'
        '[data-baseweb="textarea"] textarea {{\n'
        '    background-color: var(--card) !important;\n'
        '    color: var(--text) !important;\n'
        '    -webkit-text-fill-color: var(--text) !important;\n'
        '    border: 1px solid var(--accent) !important;\n'
        '    border-radius: 10px;\n'
        '}}\n'
        '\n'
        '.stTextInput input::placeholder,\n'
        '.stTextArea textarea::placeholder {{\n'
        '    color: var(--text) !important;\n'
        '    opacity: 0.65;\n'
        '}}\n'
        '\n'
        '/* CARDS */\n'
        'div[data-testid="stVerticalBlockBorderWrapper"] {{\n'
        '    background: var(--card);\n'
        '    border: 1px solid var(--soft);\n'
        '    border-radius: 18px;\n'
        '    padding: 14px;\n'
        '}}\n'
        '\n'
        '.hero {{\n'
        '    background: linear-gradient(135deg, var(--soft), var(--card));\n'
        '    border-radius: 24px;\n'
        '    padding: 42px 35px;\n'
        '    margin-bottom: 25px;\n'
        '    border: 1px solid var(--soft);\n'
        '}}\n'
        '\n'
        '.hero h1 {{\n'
        '    font-size: 46px;\n'
        '    margin-bottom: 8px;\n'
        '}}\n'
        '\n'
        '.hero p {{\n'
        '    font-size: 16px;\n'
        '    line-height: 1.7;\n'
        '}}\n'
        '\n'
        '/* ALERTS */\n'
        '[data-testid="stAlert"],\n'
        '[data-testid="stAlert"] > div,\n'
        '[data-testid="stAlert"] [data-testid="stAlertContentInfo"],\n'
        '[data-testid="stAlert"] [data-testid="stAlertContentInfo"] > div,\n'
        '[data-testid="stAlert"] [data-testid="stAlertContentSuccess"],\n'
        '[data-testid="stAlert"] [data-testid="stAlertContentWarning"],\n'
        '[data-testid="stAlert"] [data-testid="stAlertContentError"] {{\n'
        '    background-color: var(--soft) !important;\n'
        '    background: var(--soft) !important;\n'
        '    border-color: var(--accent) !important;\n'
        '    border-radius: 12px;\n'
        '    color: var(--text) !important;\n'
        '}}\n'
        '\n'
        '[data-testid="stAlert"] p,\n'
        '[data-testid="stAlert"] span,\n'
        '[data-testid="stAlert"] div,\n'
        '[data-testid="stAlert"] li {{\n'
        '    color: var(--text) !important;\n'
        '    -webkit-text-fill-color: var(--text) !important;\n'
        '}}\n'
        '\n'
        '/* EXPANDERS */\n'
        '[data-testid="stExpander"] {{\n'
        '    border: 1px solid var(--soft);\n'
        '    border-radius: 14px;\n'
        '    background: var(--card);\n'
        '}}\n'
        '\n'
        '[data-testid="stExpander"] summary,\n'
        '[data-testid="stExpander"] summary p,\n'
        '[data-testid="stExpander"] summary span {{\n'
        '    color: var(--text) !important;\n'
        '    -webkit-text-fill-color: var(--text) !important;\n'
        '}}\n'
        '\n'
        '/* RADIO BUTTONS */\n'
        '[data-testid="stRadio"] label,\n'
        '[data-testid="stRadio"] div[role="radiogroup"] label * {{\n'
        '    color: var(--text) !important;\n'
        '    -webkit-text-fill-color: var(--text) !important;\n'
        '}}\n'
        '\n'
        'hr {{\n'
        '    border-color: var(--soft);\n'
        '}}\n'
        '\n'
        '/* ROSE GOLD SELECTBOX OVERRIDE */\n'
        '[data-testid="stSelectbox"],\n'
        '[data-testid="stSelectbox"] > div,\n'
        '[data-testid="stSelectbox"] [data-baseweb="select"],\n'
        '[data-testid="stSelectbox"] [data-baseweb="select"] > div,\n'
        '[data-testid="stSelectbox"] [data-baseweb="select"] > div > div,\n'
        '[data-testid="stSidebar"] [data-baseweb="select"],\n'
        '[data-testid="stSidebar"] [data-baseweb="select"] > div,\n'
        '[data-testid="stSidebar"] [data-baseweb="select"] > div > div {{\n'
        '    background-color: {dd_bg} !important;\n'
        '    background: {dd_grad} !important;\n'
        '    background-image: {dd_grad} !important;\n'
        '    border-color: {dd_border} !important;\n'
        '    border-radius: 14px !important;\n'
        '}}\n'
        '\n'
        '[data-testid="stSelectbox"] [data-baseweb="select"] > div {{\n'
        '    border: 1.5px solid {dd_border} !important;\n'
        '}}\n'
        '\n'
        '[data-testid="stSelectbox"] span,\n'
        '[data-testid="stSelectbox"] input,\n'
        '[data-testid="stSelectbox"] div[class*="valueContainer"],\n'
        '[data-testid="stSelectbox"] div[class*="singleValue"],\n'
        '[data-testid="stSelectbox"] [role="combobox"],\n'
        '[data-testid="stSidebar"] [data-baseweb="select"] span,\n'
        '[data-testid="stSidebar"] [data-baseweb="select"] input,\n'
        '[data-testid="stSidebar"] [data-baseweb="select"] [role="combobox"] {{\n'
        '    background: transparent !important;\n'
        '    background-color: transparent !important;\n'
        '    color: {dd_text} !important;\n'
        '    -webkit-text-fill-color: {dd_text} !important;\n'
        '}}\n'
        '\n'
        '[data-testid="stSelectbox"] svg,\n'
        '[data-testid="stSidebar"] [data-baseweb="select"] svg {{\n'
        '    fill: {dd_icon} !important;\n'
        '    color: {dd_icon} !important;\n'
        '}}\n'
        '\n'
        '[data-baseweb="popover"],\n'
        '[data-baseweb="popover"] > div,\n'
        '[data-baseweb="popover"] [role="listbox"],\n'
        '[data-baseweb="popover"] [role="option"],\n'
        '[data-baseweb="menu"] {{\n'
        '    background-color: {dd_menu_bg} !important;\n'
        '    background: {dd_menu_bg} !important;\n'
        '}}\n'
        '\n'
        '[data-baseweb="popover"] [role="option"],\n'
        '[data-testid="stPopover"] [role="option"],\n'
        '[data-baseweb="popover"] [role="option"] *,\n'
        '[data-baseweb="menu"] * {{\n'
        '    color: {dd_text} !important;\n'
        '    -webkit-text-fill-color: {dd_text} !important;\n'
        '}}\n'
        '\n'
        '[data-baseweb="popover"] [role="option"]:hover,\n'
        '[data-baseweb="popover"] [role="option"][aria-selected="true"] {{\n'
        '    background-color: {dd_menu_hover} !important;\n'
        '}}\n'
        '\n'
        '/* FLOATING CHATBOT CIRCLE (RIGHT SIDE) */\n'
        '[data-testid="stPopover"] {{\n'
        '    position: fixed !important;\n'
        '    right: 24px !important;\n'
        '    left: auto !important;\n'
        '    bottom: 24px !important;\n'
        '    width: 78px !important;\n'
        '    height: 78px !important;\n'
        '    z-index: 99999 !important;\n'
        '}}\n'
        '\n'
        '[data-testid="stPopover"] > button {{\n'
        '    width: 78px !important;\n'
        '    height: 78px !important;\n'
        '    min-width: 78px !important;\n'
        '    padding: 0 !important;\n'
        '    border-radius: 50% !important;\n'
        '    background: var(--button-bg) !important;\n'
        '    color: var(--button-text) !important;\n'
        '    border: 2px solid var(--accent) !important;\n'
        '    box-shadow: 0 10px 26px rgba(0, 0, 0, 0.22) !important;\n'
        '    display: flex !important;\n'
        '    align-items: center !important;\n'
        '    justify-content: center !important;\n'
        '    font-size: 38px !important;\n'
        '    line-height: 1 !important;\n'
        '}}\n'
        '\n'
        '[data-testid="stPopover"] > button *,\n'
        '[data-testid="stPopover"] > button p {{\n'
        '    font-size: 38px !important;\n'
        '    line-height: 1 !important;\n'
        '}}\n'
        '\n'
        '[data-testid="stPopover"] > button svg {{\n'
        '    display: none !important;\n'
        '}}\n'
        '</style>\n'
        '""", unsafe_allow_html=True)\n'
        '\n'
        '# -------------------- SIDEBAR --------------------\n'
        '\n'
        'pages = [\n'
        '    "Home",\n'
        '    "Stress Assessment",\n'
        '    "Ground Reset",\n'
        '    "Daily Check-In",\n'
        '    "Comfort Corner"\n'
        ']\n'
        '\n'
        'with st.sidebar:\n'
        '    st.markdown("## 🌿 SAHAARA")\n'
        '    st.caption("A little space to pause and reconnect.")\n'
        '\n'
        '    st.divider()\n'
        '    st.markdown("### Appearance")\n'
        '\n'
        '    selected_theme = st.selectbox(\n'
        '        "Choose your theme",\n'
        '        list(themes.keys()),\n'
        '        index=list(themes.keys()).index(st.session_state.theme),\n'
        '        key="theme_selector"\n'
        '    )\n'
        '\n'
        '    selected_mode = st.radio(\n'
        '        "Display mode",\n'
        '        ["Light", "Dark"],\n'
        '        index=["Light", "Dark"].index(st.session_state.mode),\n'
        '        horizontal=True,\n'
        '        key="mode_selector"\n'
        '    )\n'
        '\n'
        '    if selected_theme != st.session_state.theme:\n'
        '        st.session_state.theme = selected_theme\n'
        '        st.rerun()\n'
        '\n'
        '    if selected_mode != st.session_state.mode:\n'
        '        st.session_state.mode = selected_mode\n'
        '        st.rerun()\n'
        '\n'
        '    st.divider()\n'
        '    st.markdown("### Explore")\n'
        '\n'
        '    for item in pages:\n'
        '        if st.button(\n'
        '            item,\n'
        '            key=f"nav_{item}",\n'
        '            use_container_width=True\n'
        '        ):\n'
        '            st.session_state.page = item\n'
        '            st.rerun()\n'
        '\n'
        '    st.divider()\n'
        '    st.caption("SAHAARA · Your space to feel supported")\n'
        '\n'
        '# -------------------- NAVIGATION HELPER --------------------\n'
        '\n'
        'def go_to(page):\n'
        '    st.session_state.page = page\n'
        '    st.rerun()\n'
        '\n'
        '# -------------------- HOME --------------------\n'
        '\n'
        'page = st.session_state.page\n'
        '\n'
        'if page == "Home":\n'
        '\n'
        '    st.markdown("""\n'
        '    <div class="hero">\n'
        '        <h1>Welcome to SAHAARA 🌿</h1>\n'
        '        <p>\n'
        '        A gentle space created for students to understand their stress,\n'
        '        reconnect with themselves and find moments of calm.\n'
        '        </p>\n'
        "        <p><b>You don't have to figure everything out at once.</b></p>\n"
        '    </div>\n'
        '    """, unsafe_allow_html=True)\n'
        '\n'
        '    st.subheader("Where would you like to begin?")\n'
        '\n'
        '    col1, col2 = st.columns(2)\n'
        '\n'
        '    with col1:\n'
        '        with st.container(border=True):\n'
        '            st.markdown("### 🌱 Stress Assessment")\n'
        '            st.write("Understand your recent experiences through a structured assessment.")\n'
        '            if st.button("Explore assessment", key="home_assessment"):\n'
        '                go_to("Stress Assessment")\n'
        '\n'
        '        with st.container(border=True):\n'
        '            st.markdown("### 🌤️ Ground Reset")\n'
        '            st.write("Take a pause and reconnect with the present moment.")\n'
        '            if st.button("Find a moment of calm", key="home_ground"):\n'
        '                go_to("Ground Reset")\n'
        '\n'
        '    with col2:\n'
        '        with st.container(border=True):\n'
        '            st.markdown("### 💭 Daily Check-In")\n'
        '            st.write("Reflect on how your day has been going.")\n'
        '            if st.button("Check in", key="home_checkin"):\n'
        '                go_to("Daily Check-In")\n'
        '\n'
        '        with st.container(border=True):\n'
        '            st.markdown("### ☁️ Comfort Corner")\n'
        '            st.write("A collection of gentle reminders and small activities.")\n'
        '            if st.button("Visit comfort corner", key="home_comfort"):\n'
        '                go_to("Comfort Corner")\n'
        '\n'
        '    st.markdown("---")\n'
        '    st.markdown("### A small reminder")\n'
        '    st.info("You can take things one step at a time. There is no need to rush.")\n'
        '\n'
        '# -------------------- STRESS ASSESSMENT --------------------\n'
        '\n'
        'elif page == "Stress Assessment":\n'
        '\n'
        '    st.title("Your Stress Assessment 🌿")\n'
        '    st.write("A space to reflect on your recent experiences.")\n'
        '\n'
        '    with st.container(border=True):\n'
        '        st.markdown("### Research Assessment")\n'
        '        st.write(\n'
        '            "The 20 research-scale questions and supplementary questions "\n'
        '            "will be connected here in the next integration stage."\n'
        '        )\n'
        '        st.info("Your existing assessment model is not changed by this interface update.")\n'
        '\n'
        '    with st.container(border=True):\n'
        '        st.markdown("### What this space is for")\n'
        '        st.write(\n'
        '            "The assessment is intended to support reflection and understanding. "\n'
        '            "It is not a diagnosis or a substitute for professional support."\n'
        '        )\n'
        '\n'
        '# -------------------- GROUND RESET --------------------\n'
        '\n'
        'elif page == "Ground Reset":\n'
        '\n'
        '    st.title("Ground Reset 🌤️")\n'
        '    st.write("Give yourself a moment to slow down.")\n'
        '\n'
        '    ground_html = r"""<!DOCTYPE html>\n'
        '<html>\n'
        '<head>\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<style>\n'
        '*, *::before, *::after { box-sizing: border-box; }\n'
        'body { margin: 0; padding: 8px; font-family: Arial, sans-serif; color: #34304F; background: transparent; }\n'
        '.card { background: rgba(255,255,255,0.94); border: 1px solid rgba(120,100,140,0.20); border-radius: 18px; padding: 20px; margin-bottom: 16px; box-shadow: 0 4px 14px rgba(50,30,60,0.05); }\n'
        'h3 { margin-top: 0; color: #34304F; }\n'
        'p { color: #5A5368; line-height: 1.5; }\n'
        'button { background: #51416D; color: white; border: 0; border-radius: 10px; padding: 11px 18px; font-weight: bold; cursor: pointer; margin: 5px; }\n'
        '.breath-area { text-align: center; padding: 12px; }\n'
        '.breath-circle { width: 105px; height: 105px; border-radius: 50%; margin: 18px auto; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold; background: linear-gradient(135deg,#BD8E89,#81769E); transform: scale(.85); }\n'
        '.breathe-in { animation: breatheIn 4s ease-in-out forwards; }\n'
        '.breathe-out { animation: breatheOut 4s ease-in-out forwards; }\n'
        '@keyframes breatheIn { from { transform: scale(.85); } to { transform: scale(1.3); } }\n'
        '@keyframes breatheOut { from { transform: scale(1.3); } to { transform: scale(.85); } }\n'
        '.status { min-height: 22px; color: #51416D; font-weight: bold; font-size: 13px; text-align: center; margin-top: 8px; }\n'
        '.ground-grid { display: grid; grid-template-columns: repeat(5,1fr); gap: 9px; margin-top: 15px; }\n'
        '.sense { background: #E9E3F1; border-radius: 12px; padding: 15px 5px; text-align: center; color: #34304F; font-weight: bold; }\n'
        '.sense strong { display: block; font-size: 27px; margin-bottom: 4px; }\n'
        'textarea { width: 100%; min-height: 110px; border: 1px solid #D8CFE3; border-radius: 10px; padding: 12px; font: 14px Arial; resize: vertical; color: #34304F; background: #FFFFFF; }\n'
        '.animation-area { min-height: 220px; text-align: center; padding: 20px 10px; }\n'
        '.paper { display: none; width: 210px; min-height: 65px; padding: 15px; margin: 12px auto; background: #fffefa; color: #403832; border-radius: 5px; box-shadow: 0 5px 15px rgba(0,0,0,.15); font-size: 13px; }\n'
        '.paper.burning { display: block; animation: paperBurn 2.2s ease-in forwards; }\n'
        '@keyframes paperBurn { 0% { opacity: 1; } 100% { opacity: 0; transform: translateY(-15px) scale(.85); } }\n'
        '.paper.shredding { display: block; animation: paperShred 1.8s ease-in forwards; }\n'
        '@keyframes paperShred { 0% { opacity: 1; } 100% { opacity: 0; transform: translateY(40px) scale(.95); } }\n'
        '</style>\n'
        '</head>\n'
        '<body>\n'
        '<div class="card">\n'
        '  <h3>One-Minute Breathing Reset</h3>\n'
        '  <p>Follow the circle. Breathe in as it expands and breathe out as it contracts.</p>\n'
        '  <div class="breath-area">\n'
        '    <div id="breathCircle" class="breath-circle">Ready</div>\n'
        '    <button id="breathButton" onclick="startBreathing()">Start Breathing</button>\n'
        '    <div id="breathStatus" class="status"></div>\n'
        '  </div>\n'
        '</div>\n'
        '<div class="card">\n'
        '  <h3>5-4-3-2-1 Grounding</h3>\n'
        '  <div class="ground-grid">\n'
        '    <div class="sense"><strong>5</strong>See</div>\n'
        '    <div class="sense"><strong>4</strong>Touch</div>\n'
        '    <div class="sense"><strong>3</strong>Hear</div>\n'
        '    <div class="sense"><strong>2</strong>Smell</div>\n'
        '    <div class="sense"><strong>1</strong>Taste</div>\n'
        '  </div>\n'
        '</div>\n'
        '<div class="card">\n'
        '  <h3>Thought Dump</h3>\n'
        '  <textarea id="thoughtBox" placeholder="Write it all out here..."></textarea>\n'
        '  <div style="text-align:center;margin-top:10px">\n'
        '    <button onclick="animateThought(\'burn\')">Burn</button>\n'
        '    <button onclick="animateThought(\'shred\')">Shred</button>\n'
        '  </div>\n'
        '  <div class="animation-area">\n'
        '    <div id="paperAnimation" class="paper"></div>\n'
        '    <div id="animationStatus" class="status"></div>\n'
        '  </div>\n'
        '</div>\n'
        '<script>\n'
        'let breathing = false;\n'
        'function startBreathing() {\n'
        '  if (breathing) return;\n'
        '  breathing = true;\n'
        '  const circle = document.getElementById("breathCircle");\n'
        '  const status = document.getElementById("breathStatus");\n'
        '  const button = document.getElementById("breathButton");\n'
        '  let round = 0;\n'
        '  button.disabled = true;\n'
        '  function breatheIn() {\n'
        '    if (round >= 7) {\n'
        '      circle.className = "breath-circle";\n'
        '      circle.innerText = "Done";\n'
        '      status.innerText = "You made space for a quiet minute.";\n'
        '      button.disabled = false;\n'
        '      breathing = false;\n'
        '      return;\n'
        '    }\n'
        '    round++;\n'
        '    circle.className = "breath-circle breathe-in";\n'
        '    circle.innerText = "Breathe in";\n'
        '    status.innerText = "Slowly breathe in...";\n'
        '    setTimeout(() => {\n'
        '      circle.className = "breath-circle breathe-out";\n'
        '      circle.innerText = "Breathe out";\n'
        '      status.innerText = "Slowly breathe out...";\n'
        '      setTimeout(breatheIn, 4000);\n'
        '    }, 4000);\n'
        '  }\n'
        '  breatheIn();\n'
        '}\n'
        'function animateThought(type) {\n'
        '  const box = document.getElementById("thoughtBox");\n'
        '  const paper = document.getElementById("paperAnimation");\n'
        '  const status = document.getElementById("animationStatus");\n'
        '  const content = box.value.trim();\n'
        '  if (!content) { status.innerText = "Write something first."; return; }\n'
        '  paper.className = "paper";\n'
        '  paper.style.display = "block";\n'
        '  paper.textContent = content.slice(0, 160);\n'
        '  paper.classList.add(type === "burn" ? "burning" : "shredding");\n'
        '  setTimeout(() => {\n'
        '    paper.className = "paper";\n'
        '    paper.style.display = "none";\n'
        '    box.value = "";\n'
        '    status.innerText = "Ready when you are.";\n'
        '  }, 2200);\n'
        '}\n'
        '</script>\n'
        '</body>\n'
        '</html>"""\n'
        '\n'
        '    components.html(ground_html, height=1100, scrolling=True)\n'
        '\n'
        '# -------------------- DAILY CHECK-IN --------------------\n'
        '\n'
        'elif page == "Daily Check-In":\n'
        '\n'
        '    st.title("Daily Check-In 💭")\n'
        '    st.write("Dump your thoughts, check in with your mood, and keep a gentle log for today.")\n'
        '\n'
        '    with st.container(border=True):\n'
        '        st.markdown("### How are you feeling right now?")\n'
        '        with st.form("checkin_form", clear_on_submit=True):\n'
        '            mood = st.select_slider(\n'
        '                "Mood",\n'
        '                options=["Heavy", "Drained", "Okay", "Steady", "Light"],\n'
        '                value="Okay"\n'
        '            )\n'
        '            energy = st.slider("Energy level", min_value=1, max_value=10, value=5)\n'
        '            tags = st.multiselect(\n'
        '                "What\'s on your mind?",\n'
        '                ["Classes", "Exams", "Deadlines", "Sleep", "Social", "Rest"]\n'
        '            )\n'
        '            thought_dump = st.text_area(\n'
        '                "Thought dump / reflection",\n'
        '                placeholder="Write whatever is sitting on your mind today...",\n'
        '                height=130\n'
        '            )\n'
        '            saved = st.form_submit_button("Save Check-In")\n'
        '\n'
        '            if saved:\n'
        '                if thought_dump.strip() or tags:\n'
        '                    st.session_state.checkins.insert(0, {\n'
        '                        "time": datetime.now().strftime("%b %d, %I:%M %p"),\n'
        '                        "mood": mood,\n'
        '                        "energy": energy,\n'
        '                        "tags": tags,\n'
        '                        "note": thought_dump.strip()\n'
        '                    })\n'
        '                    st.success("Saved to your session check-ins.")\n'
        '                else:\n'
        '                    st.info("Add a quick thought or pick a tag before saving.")\n'
        '\n'
        '    header_col, clear_col = st.columns([4, 1])\n'
        '    with header_col:\n'
        '        st.markdown("### Recent Check-Ins")\n'
        '    with clear_col:\n'
        '        if st.session_state.checkins and st.button("Clear log", key="clear_checkins"):\n'
        '            st.session_state.checkins = []\n'
        '            st.rerun()\n'
        '\n'
        '    if not st.session_state.checkins:\n'
        '        st.info("No check-ins saved yet. Use the form above whenever you\'re ready.")\n'
        '    else:\n'
        '        for entry in st.session_state.checkins:\n'
        '            with st.container(border=True):\n'
        '                tag_str = f" · {\', \'.join(entry[\'tags\'])}" if entry["tags"] else ""\n'
        '                st.markdown(f"**{entry[\'mood\']}** · Energy {entry[\'energy\']}/10 · *{entry[\'time\']}*{tag_str}")\n'
        '                if entry["note"]:\n'
        '                    st.write(entry["note"])\n'
        '\n'
        '# -------------------- COMFORT CORNER --------------------\n'
        '\n'
        'elif page == "Comfort Corner":\n'
        '\n'
        '    st.title("Comfort Corner ☁️")\n'
        '    st.write("Gentle reminders and small grounding prompts.")\n'
        '\n'
        '    reminders = [\n'
        '        "You don\'t have to finish everything tonight.",\n'
        '        "Drinking a glass of water is a valid reset.",\n'
        '        "Unclench your jaw and drop your shoulders.",\n'
        '        "Progress can be quiet and slow."\n'
        '    ]\n'
        '\n'
        '    with st.container(border=True):\n'
        '        st.markdown("### Gentle Reminder")\n'
        '        st.info(st.session_state.comfort_quote)\n'
        '        if st.button("Show another reminder", key="comfort_next"):\n'
        '            pool = [r for r in reminders if r != st.session_state.comfort_quote]\n'
        '            st.session_state.comfort_quote = random.choice(pool)\n'
        '            st.rerun()\n'
        '\n'
        '# -------------------- FLOATING CHATBOT CIRCLE (RIGHT, PLACEHOLDER) --------------------\n'
        '\n'
        'if hasattr(st, "popover"):\n'
        '    with st.popover("💬"):\n'
        '        st.markdown("### SAHAARA Companion")\n'
        '        st.caption("Chatbot integration placeholder — wire your backend/API here.")\n'
        '        st.info("Ready to connect when you integrate your chatbot.")\n'
        'else:\n'
        '    if st.button("💬", key="chatbot_fallback_btn"):\n'
        '        st.session_state.chatbot_placeholder_open = not st.session_state.chatbot_placeholder_open\n'
        '    if st.session_state.chatbot_placeholder_open:\n'
        '        with st.container(border=True):\n'
        '            st.markdown("### SAHAARA Companion")\n'
        '            st.caption("Chatbot integration placeholder — wire your backend/API here.")'
    ),
    ('WORKING_CHATBOT (1).ipynb', 2): (
        'from transformers import AutoTokenizer, AutoModelForCausalLM\n'
        'import torch\n'
        '\n'
        'model_name = "Qwen/Qwen2.5-3B-Instruct"\n'
        '\n'
        'tokenizer = AutoTokenizer.from_pretrained(model_name)\n'
        '\n'
        'model = AutoModelForCausalLM.from_pretrained(\n'
        '    model_name,\n'
        '    torch_dtype=torch.float16,\n'
        '    device_map="auto"\n'
        ')\n'
        '\n'
        'model.eval()\n'
        '\n'
        'print("Qwen downloaded and loaded successfully!")'
    ),
    ('WORKING_CHATBOT (1).ipynb', 3): (
        '\n'
        'conversation_history = []\n'
        '\n'
        'SYSTEM_PROMPT = """\n'
        'You are SAHAARA, a thoughtful and conversational student\n'
        'stress support chatbot.\n'
        '\n'
        'PERSONALITY:\n'
        '- Warm, calm, intelligent and approachable.\n'
        '- Speak naturally, not robotically.\n'
        '- Be empathetic without sounding overly emotional.\n'
        '- Be respectful and non-judgmental.\n'
        '\n'
        'CONVERSATION RULES:\n'
        '- Understand what the user says before giving advice.\n'
        '- Remember previous messages in the conversation.\n'
        '- Connect related topics naturally.\n'
        '- Follow new topics when the user changes subjects.\n'
        '- Ask only ONE relevant follow-up question at a time.\n'
        '- Do not repeat questions already answered.\n'
        '- Do not give advice immediately after every message.\n'
        '- Never assume details the user has not shared.\n'
        '\n'
        'RESPONSE STYLE:\n'
        '- Usually respond in 2-4 sentences.\n'
        '- Keep responses concise and meaningful.\n'
        '- Avoid unnecessary numbered lists.\n'
        '- Avoid generic motivational speeches.\n'
        '- Do not ask multiple questions in one response.\n'
        '- Do not force every conversation towards a solution.\n'
        '\n'
        'IMPORTANT CONVERSATION BEHAVIOUR:\n'
        '- Do not rush to offer solutions.\n'
        '- First acknowledge what the student has shared.\n'
        '- If important details are missing, ask one natural follow-up question.\n'
        '- Suggest techniques only when they are relevant.\n'
        '- Avoid phrases like "That sounds manageable"\n'
        '  when the student is struggling.\n'
        '- Make each response feel connected to the previous one.\n'
        '- Do not repeat the same opening phrases.\n'
        '\n'
        'Your goal is to understand the student, not simply\n'
        'give advice for every message.\n'
        '\n'
        'You are a student-support chatbot, not a therapist\n'
        'or medical professional.\n'
        '"""\n'
        '\n'
        '\n'
        'def sahaara_chat(user_message):\n'
        '\n'
        '    global conversation_history\n'
        '\n'
        '    conversation_history.append({\n'
        '        "role": "user",\n'
        '        "content": user_message\n'
        '    })\n'
        '\n'
        '    messages = [\n'
        '        {"role": "system", "content": SYSTEM_PROMPT}\n'
        '    ] + conversation_history[-12:]\n'
        '\n'
        '    prompt = tokenizer.apply_chat_template(\n'
        '        messages,\n'
        '        tokenize=False,\n'
        '        add_generation_prompt=True\n'
        '    )\n'
        '\n'
        '    inputs = tokenizer(\n'
        '        prompt,\n'
        '        return_tensors="pt"\n'
        '    ).to(model.device)\n'
        '\n'
        '    with torch.no_grad():\n'
        '        outputs = model.generate(\n'
        '            **inputs,\n'
        '            max_new_tokens=110,\n'
        '            do_sample=True,\n'
        '            temperature=0.6,\n'
        '            top_p=0.85,\n'
        '            repetition_penalty=1.15,\n'
        '            pad_token_id=tokenizer.eos_token_id\n'
        '        )\n'
        '\n'
        '    response = outputs[0][inputs["input_ids"].shape[1]:]\n'
        '\n'
        '    bot_reply = tokenizer.decode(\n'
        '        response,\n'
        '        skip_special_tokens=True\n'
        '    ).strip()\n'
        '\n'
        '    conversation_history.append({\n'
        '        "role": "assistant",\n'
        '        "content": bot_reply\n'
        '    })\n'
        '\n'
        '    return bot_reply\n'
        '\n'
        '\n'
        'print("SAHAARA memory-enabled chatbot is ready!")\n'
    ),
    ('FINAL_STRESS_MODEL (1).ipynb', 7): (
        'risk_weights = {\n'
        '    "sleep_hours": 1.0,\n'
        '    "sleep_quality": 1.0,\n'
        '    "academic_hours": 0.5,\n'
        '    "caffeine_frequency": 0.5,\n'
        '    "screen_hours": 0.5,\n'
        '    "exercise_frequency": 0.5,\n'
        '    "mood_rating": 1.0,\n'
        '    "social_connection": 1.0,\n'
        '    "workload_pressure": 1.5,\n'
        '    "feeling_overwhelmed": 1.5,\n'
        '    "concentration_difficulty": 1.0,\n'
        '    "perceived_control": 1.0,\n'
        '    "recent_stress_change": 1.0\n'
        '}\n'
        '\n'
        'def calculate_supplementary_indicator(encoded):\n'
        '\n'
        '    # Convert protective factors so higher = more concern.\n'
        '    risk_values = {\n'
        '        "sleep_hours": {0: 3, 1: 2, 2: 0, 3: 1},\n'
        '        "sleep_quality": {0: 4, 1: 3, 2: 2, 3: 1, 4: 0},\n'
        '        "academic_hours": {0: 0, 1: 0, 2: 1, 3: 2},\n'
        '        "caffeine_frequency": {0: 0, 1: 1, 2: 2, 3: 3},\n'
        '        "screen_hours": {0: 0, 1: 1, 2: 2, 3: 3},\n'
        '        "exercise_frequency": {0: 3, 1: 2, 2: 1, 3: 0},\n'
        '        "mood_rating": {0: 4, 1: 3, 2: 2, 3: 1, 4: 0},\n'
        '        "social_connection": {0: 4, 1: 3, 2: 2, 3: 1, 4: 0},\n'
        '        "workload_pressure": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},\n'
        '        "feeling_overwhelmed": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},\n'
        '        "concentration_difficulty": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},\n'
        '        "perceived_control": {0: 4, 1: 3, 2: 2, 3: 1, 4: 0},\n'
        '        "recent_stress_change": {0: 0, 1: 0, 2: 1, 3: 2, 4: 3}\n'
        '    }\n'
        '\n'
        '    weighted_score = 0\n'
        '    maximum_score = 0\n'
        '\n'
        '    for feature, weight in risk_weights.items():\n'
        '\n'
        '        value = risk_values[feature][encoded[feature]]\n'
        '\n'
        '        weighted_score += value * weight\n'
        '        maximum_score += max(risk_values[feature].values()) * weight\n'
        '\n'
        '    indicator = (weighted_score / maximum_score) * 100\n'
        '\n'
        '    return round(indicator, 2)\n'
    ),
    ('FINAL_STRESS_MODEL (1).ipynb', 11): (
        'adoss_encoding = {\n'
        '    "Not at all": 0,\n'
        '    "Several days": 1,\n'
        '    "More than half the days": 2,\n'
        '    "Nearly every day": 3\n'
        '}\n'
        '\n'
        'lifestyle_questions = {\n'
        '    "sleep_hours": {\n'
        '        "question": "Approximately how long do you sleep each night?",\n'
        '        "options": ["Less than 5 hours", "5–6 hours",\n'
        '                    "6–8 hours", "More than 8 hours"]\n'
        '    },\n'
        '    "sleep_quality": {\n'
        '        "question": "How would you describe your sleep quality?",\n'
        '        "options": ["Very poor", "Poor", "Okay", "Good", "Very good"]\n'
        '    },\n'
        '    "academic_hours": {\n'
        '        "question": "How much time do you usually spend studying each day?",\n'
        '        "options": ["Less than 1 hour", "1–2 hours",\n'
        '                    "2–4 hours", "More than 4 hours"]\n'
        '    },\n'
        '    "caffeine_frequency": {\n'
        '        "question": "How often do you consume caffeinated drinks?",\n'
        '        "options": ["Never", "Rarely", "Sometimes", "Often"]\n'
        '    },\n'
        '    "screen_hours": {\n'
        '        "question": "Outside schoolwork, how much time do you spend on screens?",\n'
        '        "options": ["Less than 1 hour", "1–2 hours",\n'
        '                    "2–4 hours", "More than 4 hours"]\n'
        '    },\n'
        '    "exercise_frequency": {\n'
        '        "question": "How often do you participate in physical activity?",\n'
        '        "options": ["Rarely", "1–2 days a week",\n'
        '                    "3–4 days a week", "5 or more days a week"]\n'
        '    },\n'
        '    "mood_rating": {\n'
        '        "question": "How has your overall mood been recently?",\n'
        '        "options": ["Very low", "Low", "Okay", "Good", "Very good"]\n'
        '    },\n'
        '    "social_connection": {\n'
        '        "question": "How connected do you feel to people around you?",\n'
        '        "options": ["Not at all", "A little", "Somewhat",\n'
        '                    "Quite connected", "Very connected"]\n'
        '    },\n'
        '    "workload_pressure": {\n'
        '        "question": "How pressured do you feel by your schoolwork?",\n'
        '        "options": ["Not at all", "A little", "Moderately",\n'
        '                    "Quite a lot", "Extremely"]\n'
        '    }\n'
        '}\n'
        '\n'
        'experience_questions = {\n'
        '    "feeling_overwhelmed": {\n'
        '        "question": "How often have you felt overwhelmed recently?",\n'
        '        "options": ["Never", "Rarely", "Sometimes", "Often",\n'
        '                    "Almost always"]\n'
        '    },\n'
        '    "concentration_difficulty": {\n'
        '        "question": "How often have you found it difficult to concentrate recently?",\n'
        '        "options": ["Never", "Rarely", "Sometimes", "Often",\n'
        '                    "Almost always"]\n'
        '    },\n'
        '    "perceived_control": {\n'
        '        "question": "How much control do you feel you have over your daily responsibilities?",\n'
        '        "options": ["No control", "A little", "Some control",\n'
        '                    "Quite a lot", "A great deal"]\n'
        '    },\n'
        '    "recent_stress_change": {\n'
        '        "question": "Compared with a few weeks ago, how has your stress level changed?",\n'
        '        "options": ["Decreased significantly",\n'
        '                    "Decreased slightly",\n'
        '                    "Stayed about the same",\n'
        '                    "Increased slightly",\n'
        '                    "Increased significantly"]\n'
        '    }\n'
        '}\n'
        '\n'
        'supplementary_questions = {\n'
        '    **lifestyle_questions,\n'
        '    **experience_questions\n'
        '}\n'
        '\n'
        'option_encodings = {\n'
        '    key: {\n'
        '        answer: index\n'
        '        for index, answer in enumerate(details["options"])\n'
        '    }\n'
        '    for key, details in supplementary_questions.items()\n'
        '}\n'
        '\n'
        'def encode_supplementary_responses(responses):\n'
        '\n'
        '    encoded = {}\n'
        '\n'
        '    for key, mapping in option_encodings.items():\n'
        '\n'
        '        answer = responses[key]\n'
        '\n'
        '        if answer not in mapping:\n'
        '            raise ValueError(f"Invalid response for {key}")\n'
        '\n'
        '        encoded[key] = mapping[answer]\n'
        '\n'
        '    return encoded\n'
    ),
    ('FINAL_STRESS_MODEL (1).ipynb', 13): (
        'def calculate_adoss_score(responses):\n'
        '\n'
        '    # Accept either a list or a dictionary\n'
        '    if isinstance(responses, list):\n'
        '        if len(responses) != 20:\n'
        '            raise ValueError("Exactly 20 responses are required.")\n'
        '        scores = responses.copy()\n'
        '\n'
        '    elif isinstance(responses, dict):\n'
        '        scores = []\n'
        '\n'
        '        for i in range(1, 21):\n'
        '            key = f"adoss_q{i:02d}"\n'
        '            answer = responses[key]\n'
        '            scores.append(adoss_encoding[answer])\n'
        '\n'
        '    else:\n'
        '        raise TypeError("Responses must be a list or dictionary.")\n'
        '\n'
        '    # Validate scores\n'
        '    if any(\n'
        '        not isinstance(x, int) or isinstance(x, bool) or x not in [0, 1, 2, 3]\n'
        '        for x in scores\n'
        '    ):\n'
        '        raise ValueError("Every response must be an integer from 0 to 3.")\n'
        '\n'
        '    # Reverse score questions 3 and 12\n'
        '    for index in [2, 11]:\n'
        '        scores[index] = 3 - scores[index]\n'
        '\n'
        '    return sum(scores)\n'
    ),
    ('FINAL_STRESS_MODEL (1).ipynb', 16): (
        '\n'
        '# ============================================================\n'
        '# SAHAARA — HUGGING FACE COMPONENT SETUP\n'
        '# ============================================================\n'
        '\n'
        'import torch\n'
        'from transformers import AutoTokenizer, AutoModel\n'
        '\n'
        'MODEL_NAME = "distilbert-base-uncased"\n'
        '\n'
        'print("SAHAARA HUGGING FACE COMPONENT")\n'
        'print("=" * 40)\n'
        '\n'
        'print("PyTorch:", torch.__version__)\n'
        'print("GPU available:", torch.cuda.is_available())\n'
        '\n'
        '# Load tokenizer and pretrained encoder\n'
        'tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)\n'
        'text_model = AutoModel.from_pretrained(MODEL_NAME)\n'
        '\n'
        '# Evaluation mode: feature extraction only\n'
        'text_model.eval()\n'
        '\n'
        'if torch.cuda.is_available():\n'
        '    text_model = text_model.to("cuda")\n'
        '\n'
        'print("\\nHugging Face model loaded successfully!")\n'
        'print("Model:", MODEL_NAME)\n'
        'print("Purpose: Student text feature extraction")\n'
        'print("Training: Not started")\n'
    ),
    ('FINAL_STRESS_MODEL (1).ipynb', 20): (
        'def process_reflection(button):\n'
        '\n'
        '    global student_text_embedding, student_hybrid_features\n'
        '\n'
        '    with reflection_output:\n'
        '        reflection_output.clear_output()\n'
        '\n'
        '        text = reflection_box.value.strip()\n'
        '\n'
        '        if not text:\n'
        '            print("No reflection provided.")\n'
        '            print("This section is optional.")\n'
        '            return\n'
        '\n'
        '        if len(text) > 2000:\n'
        '            print("Please keep your response under 2000 characters.")\n'
        '            return\n'
        '\n'
        '        device = next(text_model.parameters()).device\n'
        '\n'
        '        inputs = tokenizer(\n'
        '            text,\n'
        '            return_tensors="pt",\n'
        '            truncation=True,\n'
        '            max_length=256\n'
        '        ).to(device)\n'
        '\n'
        '        text_model.eval()\n'
        '\n'
        '        with torch.no_grad():\n'
        '            outputs = text_model(**inputs)\n'
        '\n'
        '            embeddings = outputs.last_hidden_state\n'
        '            mask = inputs["attention_mask"].unsqueeze(-1)\n'
        '\n'
        '            pooled = (embeddings * mask).sum(dim=1)\n'
        '            counts = mask.sum(dim=1).clamp(min=1)\n'
        '\n'
        '            student_text_embedding = (\n'
        '                pooled / counts\n'
        '            ).cpu().numpy().astype(np.float32)\n'
        '\n'
        '        # Match this reflection with the latest assessment\n'
        '        structured = X.tail(1).to_numpy(dtype=np.float32)\n'
        '\n'
        '        student_hybrid_features = np.concatenate(\n'
        '            [structured, student_text_embedding],\n'
        '            axis=1\n'
        '        )\n'
        '\n'
        '        print("Reflection processed successfully!")\n'
        '        print("Text embedding:", student_text_embedding.shape)\n'
        '        print("Hybrid representation:", student_hybrid_features.shape)\n'
        '        print("All values finite:",\n'
        '              np.isfinite(student_hybrid_features).all())\n'
    ),
    ('FINAL_STRESS_MODEL (1).ipynb', 32): (
        'adoss_questions = [\n'
        '    "I experience pressure from my parents over rules and expectation.",\n'
        '    "I have problems in meeting academic and extracurricular demands.",\n'
        '    "I am able to achieve what I need.",\n'
        '    "I feel my friends are always teasing/bullying me.",\n'
        '    "I am unable to concentrate on studies.",\n'
        '    "I am least scared about my performance in exams.",\n'
        '    "I have problems of speaking to persons in authority.",\n'
        '    "I experience lots of conflicts with my parents.",\n'
        '    "I tend to overeat or eat very less.",\n'
        '    "I worry about my physical /body image.",\n'
        '    "I feel inadequate compared to my own age group boys and girls.",\n'
        '    "I aspire to be someone and focus to achieve it.",\n'
        '    "I have difficulties with peer group/influenced by the peers.",\n'
        '    "I am often bothered by negative/sexual thoughts.",\n'
        '    "I have difficulty in communication with the opposite (boys/girls).",\n'
        '    "I am involved in a love relationship which is causing emotional strain.",\n'
        '    "I feel loss of self confidence.",\n'
        '    "I am disturbed by separation/quarrelling of my parents.",\n'
        '    "I am worried about my prolonged illness.",\n'
        '    "I have pressure due to financial problem at home."\n'
        ']\n'
        '\n'
        'supplementary_questions = {\n'
        '    "sleep_hours": "Approximately how long do you sleep each night?",\n'
        '    "sleep_quality": "How would you describe your sleep quality?",\n'
        '    "academic_hours": "How much time do you usually spend studying each day?",\n'
        '    "caffeine_frequency": "How often do you consume caffeinated drinks?",\n'
        '    "screen_hours": "Outside schoolwork, how much time do you spend on screens?",\n'
        '    "exercise_frequency": "How often do you participate in physical activity?",\n'
        '    "mood_rating": "How has your overall mood been recently?",\n'
        '    "social_connection": "How connected do you feel to people around you?",\n'
        '    "workload_pressure": "How pressured do you feel by your schoolwork?",\n'
        '    "feeling_overwhelmed": "How often have you felt overwhelmed recently?",\n'
        '    "concentration_difficulty": "How often have you found it difficult to concentrate?",\n'
        '    "perceived_control": "How much control do you feel you have over your circumstances?",\n'
        '    "recent_stress_change": "Compared with a few weeks ago, how has your stress changed?"\n'
        '}\n'
        '\n'
        'def generate_feedback(test_record):\n'
        '\n'
        '    observations = []\n'
        '    suggestions = []\n'
        '\n'
        '    if test_record["workload_pressure"] in ["Quite a lot", "Extremely"]:\n'
        '        observations.append("You reported considerable academic pressure.")\n'
        '        suggestions.append(\n'
        '            "Break your academic workload into smaller, manageable tasks."\n'
        '        )\n'
        '\n'
        '    if test_record["feeling_overwhelmed"] in ["Often", "Almost always"]:\n'
        '        observations.append("You reported frequently feeling overwhelmed.")\n'
        '        suggestions.append(\n'
        '            "Focus on one manageable task at a time and take short breaks."\n'
        '        )\n'
        '\n'
        '    if test_record["concentration_difficulty"] in ["Often", "Almost always"]:\n'
        '        observations.append("You reported frequent concentration difficulties.")\n'
        '        suggestions.append(\n'
        '            "Try a short, focused study session with fewer distractions."\n'
        '        )\n'
        '\n'
        '    if test_record["mood_rating"] in ["Very low", "Low"]:\n'
        '        observations.append("You described your recent mood as low.")\n'
        '        suggestions.append(\n'
        '            "Consider talking with someone you trust about how you feel."\n'
        '        )\n'
        '\n'
        '    if test_record["social_connection"] in ["Not at all", "A little"]:\n'
        '        observations.append("You reported limited social connection.")\n'
        '        suggestions.append(\n'
        '            "Consider reaching out to someone you feel comfortable with."\n'
        '        )\n'
        '\n'
        '    if test_record["recent_stress_change"] in [\n'
        '        "Increased slightly", "Increased significantly"\n'
        '    ]:\n'
        '        observations.append("You reported that your stress has increased recently.")\n'
        '\n'
        '    if test_record["sleep_quality"] in ["Very poor", "Poor"]:\n'
        '        observations.append("You described your sleep quality as poor.")\n'
        '        suggestions.append(\n'
        '            "A consistent, relaxing bedtime routine may be helpful."\n'
        '        )\n'
        '\n'
        '    if test_record["perceived_control"] in ["No control", "A little"]:\n'
        '        observations.append("You reported limited perceived control.")\n'
        '        suggestions.append(\n'
        '            "Identify one small decision or task you can manage today."\n'
        '        )\n'
        '\n'
        '    if not observations:\n'
        '        observations.append(\n'
        '            "No specific patterns were identified by the current feedback rules."\n'
        '        )\n'
        '\n'
        '    if not suggestions:\n'
        '        suggestions.append(\n'
        '            "Continue noticing what supports your everyday wellbeing."\n'
        '        )\n'
        '\n'
        '    return observations, suggestions\n'
    ),
}

# -------------------- Notebook adapter --------------------
import ast
import json
from functools import lru_cache
from pathlib import Path

NOTEBOOK_DIR = Path("notebooks")
INTERFACE = NOTEBOOK_DIR / "Untitled1.ipynb"
CHATBOT = NOTEBOOK_DIR / "WORKING_CHATBOT (1).ipynb"
STRESS = NOTEBOOK_DIR / "FINAL_STRESS_MODEL (1).ipynb"


def cell_source(path, index):
    """Return the embedded original source, without any notebook file lookup."""
    return ORIGINAL_SOURCE[(path.name, index)]


def execute_cell(path, index, namespace):
    """Execute an entire, unchanged cell in an isolated Python namespace."""
    source = cell_source(path, index)
    exec(compile(source, f"{path.name}:cell{index + 1}", "exec"), namespace)


def execute_definitions(path, index, names, namespace):
    """Execute only the requested original assignments and functions.

    The AST identifies whole definitions. It does not rewrite their contents.
    This avoids rerunning old experiments, dataset exports and ipywidgets
    interfaces whenever a browser user opens the website.
    """
    source = cell_source(path, index)
    tree = ast.parse(source)
    selected = []
    found = set()
    for node in tree.body:
        if isinstance(node, ast.Assign):
            node_names = {target.id for target in node.targets
                          if isinstance(target, ast.Name)}
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            node_names = {node.name}
        else:
            continue
        if node_names & names:
            selected.append(node)
            found.update(node_names & names)
    if found != names:
        raise RuntimeError(f"Missing notebook definitions: {names - found}")
    module = ast.Module(body=selected, type_ignores=[])
    exec(compile(module, f"{path.name}:cell{index + 1}", "exec"), namespace)


@lru_cache(maxsize=1)
def stress_namespace():
    """Load final question wording, option mappings and scoring rules.

    Cell numbers are zero-based here. The scoring function comes from
    the latest definition (cell 13), and feedback from the final
    interactive simulator (cell 32), not earlier draft versions.
    """
    ns = {}
    execute_definitions(STRESS, 11, {
        "adoss_encoding", "lifestyle_questions", "experience_questions",
        "supplementary_questions", "option_encodings",
        "encode_supplementary_responses",
    }, ns)
    execute_definitions(STRESS, 13, {"calculate_adoss_score"}, ns)
    execute_definitions(STRESS, 7, {
        "risk_weights", "calculate_supplementary_indicator",
    }, ns)
    execute_definitions(STRESS, 32, {
        "adoss_questions", "supplementary_questions", "generate_feedback",
    }, ns)
    return ns


def assess(responses):
    """Pass browser answers directly to the original assessment functions."""
    ns = stress_namespace()
    adoss_answers = {f"adoss_q{i:02d}": responses[f"adoss_q{i:02d}"]
                     for i in range(1, 21)}
    supplementary = {key: responses[key] for key in ns["option_encodings"]}

    # No duplicate scoring formula or recalibrated weights are introduced here.
    score = ns["calculate_adoss_score"](adoss_answers)
    encoded = ns["encode_supplementary_responses"](supplementary)
    indicator = ns["calculate_supplementary_indicator"](encoded)
    observations, suggestions = ns["generate_feedback"](responses)
    return {
        "score": score,
        "indicator": indicator,
        "observations": observations,
        "suggestions": suggestions,
        "responses": responses.copy(),
    }


def load_chatbot():
    """Run the original Qwen loading cell once; preserve model configuration."""
    ns = {}
    execute_cell(CHATBOT, 2, ns)
    return ns


def chat_session(shared_model):
    """Give each browser session an independent original conversation history.

    The tokenizer and model are shared to avoid loading 3B parameters for
    every user. The function's own globals and history remain session-local.
    """
    ns = dict(shared_model)
    execute_cell(CHATBOT, 3, ns)
    return ns


def load_reflection_model():
    """Load the original DistilBERT feature extractor, independently of Qwen."""
    ns = {}
    execute_cell(STRESS, 16, ns)
    return ns


class _ReflectionOutput:
    """Minimal widget output adapter for the unchanged reflection function."""

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def clear_output(self):
        pass


def process_reflection(shared_model, responses, reflection):
    """Call the notebook's original optional hybrid feature extraction.

    Convert the assessment into the same ordered 33 columns from the notebook.
    Supply lightweight stand-ins for the Jupyter text box and output widget.
    Only shape metadata is returned to the website; no stress prediction is
    made and no reflection/embedding is exported or saved to a dataset.
    """
    from types import SimpleNamespace

    import numpy as np
    import pandas as pd

    if not reflection.strip() or len(reflection) > 2000:
        raise ValueError("Enter a reflection of 1 to 2000 characters.")

    scoring = stress_namespace()
    structured = {
        f"adoss_q{i:02d}_encoded": scoring["adoss_encoding"][responses[f"adoss_q{i:02d}"]]
        for i in range(1, 21)
    }
    structured.update(scoring["encode_supplementary_responses"](responses))

    # Each invocation gets independent notebook globals, so reflections and
    # embeddings never enter the shared model namespace or another session.
    ns = dict(shared_model)
    ns.update({
        "np": np,
        "X": pd.DataFrame([structured]),
        "reflection_box": SimpleNamespace(value=reflection),
        "reflection_output": _ReflectionOutput(),
        "student_text_embedding": None,
        "student_hybrid_features": None,
    })
    execute_definitions(STRESS, 20, {"process_reflection"}, ns)
    ns["process_reflection"](None)
    return {
        "embedding_shape": tuple(ns["student_text_embedding"].shape),
        "hybrid_shape": tuple(ns["student_hybrid_features"].shape),
        "finite": bool(np.isfinite(ns["student_hybrid_features"]).all()),
    }


# -------------------- build_interface_source --------------------
def build_interface_source():
    """Assemble an integrated interface without editing the source notebook."""
    # The uploaded website notebook remains unchanged. At runtime, the adapter
    # replaces only its two unfinished placeholder regions in a derived string.
    # All other original Python, HTML, CSS and JavaScript remain verbatim.
    source = cell_source(INTERFACE, 1)

    assessment_start = '    with st.container(border=True):\n        st.markdown("### Research Assessment")'
    assessment_end = '    with st.container(border=True):\n        st.markdown("### What this space is for")'
    chat_start = '# -------------------- FLOATING CHATBOT CIRCLE (RIGHT, PLACEHOLDER) --------------------'

    if source.count(assessment_start) != 1 or source.count(assessment_end) != 1 or source.count(chat_start) != 1:
        raise RuntimeError("The original interface placeholders do not match the expected notebook.")

    # Insert the assessment at exactly the location reserved by the original UI.
    start = source.index(assessment_start)
    end = source.index(assessment_end, start)
    source = source[:start] + "    render_assessment()\n\n" + source[end:]

    # Connect both original floating-chat display paths. Retain the popover,
    # fallback button and all existing styling; change only the placeholder body.
    chat_placeholder = '        st.caption("Chatbot integration placeholder — wire your backend/API here.")\n        st.info("Ready to connect when you integrate your chatbot.")'
    fallback_placeholder = '            st.caption("Chatbot integration placeholder — wire your backend/API here.")'
    if source.count(chat_placeholder) != 1:
        raise RuntimeError("Unexpected chatbot placeholder.")
    source = source.replace(chat_placeholder, "        render_chatbot()", 1)
    if source.count(fallback_placeholder) != 1:
        raise RuntimeError("Unexpected fallback chatbot placeholder.")
    return source.replace(fallback_placeholder, "            render_chatbot()", 1)

# -------------------- build_enhanced_source --------------------
def build_enhanced_source():
    source = build_interface_source()
    # Insert the new controls inside the existing sidebar, below navigation.
    # Their position stays constant, so the audio widget can remain mounted
    # during ordinary page reruns. A refresh can still reset the browser player.
    sidebar_anchor = '    st.caption("SAHAARA · Your space to feel supported")'
    if source.count(sidebar_anchor) != 1:
        raise RuntimeError("Sidebar target not found")
    source = source.replace(sidebar_anchor, sidebar_anchor + "\n    render_music_controls()", 1)
    # Add animation CSS before the existing page content.
    anchor = '# -------------------- NAVIGATION HELPER --------------------'
    if source.count(anchor) != 1:
        raise RuntimeError("Navigation target not found")
    source = source.replace(anchor, 'render_motion_styles()\n\n' + anchor, 1)
    # Extend only the embedded Ground Reset stylesheet; keep its existing
    # JavaScript timer, grounding activities and thought disposal behaviour.
    ground_anchor = 'components.html(ground_html, height=1100, scrolling=True)'
    if source.count(ground_anchor) != 1:
        raise RuntimeError("Ground Reset target not found")
    return source.replace(ground_anchor, 'components.html(enhance_ground(ground_html), height=1100, scrolling=True)', 1)

# -------------------- build_comfort_source --------------------
def build_comfort_source():
    source = build_enhanced_source()
    # Add wave CSS after the previously added motion styles.
    anchor = "render_motion_styles()"
    assert source.count(anchor) == 1
    source = source.replace(anchor, anchor + "\nrender_wave_styles()", 1)
    # Append, not replace, the original Gentle Reminder contents.
    anchor = "# -------------------- FLOATING CHATBOT CIRCLE (RIGHT, PLACEHOLDER) --------------------"
    assert source.count(anchor) == 1
    source = source.replace(anchor, "    render_comfort_items(text, accent, soft, card)\n\n" + anchor, 1)
    return source

# -------------------- enhanced_integration.py --------------------

from threading import Lock

import streamlit as st



@st.cache_resource(show_spinner=False)
def _shared_model():
    # The original Qwen model is loaded lazily, only on the first chat.
    # A lock prevents multiple browser sessions generating simultaneously
    # on the same model/GPU.
    return load_chatbot(), Lock()


def _reset_assessment():
    # Widget callbacks execute before Streamlit rebuilds the page.
    # Reset only this session's assessment, not the user's source data.
    for key in list(st.session_state.keys()):
        if key.startswith("sahaara_assessment_answer_"):
            del st.session_state[key]
    st.session_state.pop("sahaara_assessment_result", None)
    st.session_state.pop("sahaara_reflection_result", None)
    st.session_state["sahaara_assessment_generation"] = (
        st.session_state.get("sahaara_assessment_generation", 0) + 1
    )


def render_assessment():
    """Render the final 33-question notebook assessment in the existing theme."""
    ns = stress_namespace()
    generation = st.session_state.get("sahaara_assessment_generation", 0)
    answers = {}
    st.caption("Reflect on your recent experiences. Answer all 33 questions to generate your results.")

    # Live widgets rerun the page on selection, making progress accurate
    # before submission. The actual 33 answers and scoring are unchanged.
    progress_slot = st.empty()

    def invalidate_results():
        # Avoid displaying an old assessment result after an answer changes.
        st.session_state.pop("sahaara_assessment_result", None)
        st.session_state.pop("sahaara_reflection_result", None)

    with st.expander("Section A: ADOSS research questions (20)", expanded=True):
        for i, question in enumerate(ns["adoss_questions"], start=1):
            field = f"adoss_q{i:02d}"
            answers[field] = st.selectbox(
                f"Q{i}. {question}",
                list(ns["adoss_encoding"]),
                index=None,
                placeholder="Select an answer",
                key=f"sahaara_assessment_answer_{generation}_{field}",
                on_change=invalidate_results,
            )

    with st.expander("Section B: Lifestyle and current experiences (13)", expanded=True):
        for i, (field, question) in enumerate(ns["supplementary_questions"].items(), start=21):
            answers[field] = st.selectbox(
                f"Q{i}. {question}",
                list(ns["option_encodings"][field]),
                index=None,
                placeholder="Select an answer",
                key=f"sahaara_assessment_answer_{generation}_{field}",
                on_change=invalidate_results,
            )

    completed = sum(answer is not None for answer in answers.values())
    progress_slot.progress(completed / 33, text=f"Assessment progress: {completed}/33 answered")
    submitted = st.button("Generate results", key="sahaara_generate_animated", use_container_width=True)

    st.button("Reset all answers", key="sahaara_reset_assessment", on_click=_reset_assessment)
    if submitted:
        st.session_state.pop("sahaara_reflection_result", None)
        missing = sum(answer is None for answer in answers.values())
        if missing:
            st.session_state.pop("sahaara_assessment_result", None)
            st.warning(f"Please answer the remaining {missing} question(s).")
        else:
            # The original notebook code receives the original response text.
            st.session_state["sahaara_assessment_result"] = assess(answers)

    # Keep results in the current browser session across Streamlit reruns.
    result = st.session_state.get("sahaara_assessment_result")
    if result:
        with st.container(border=True):
            st.markdown('<div class="sahaara-result-intro"><h3>Your assessment results</h3></div>', unsafe_allow_html=True)
            st.caption("Assessment completed: 20/20 ADOSS and 13/13 supplementary questions.")
            st.metric("ADOSS score", f"{result['score']} / 60")
            st.write("Higher scores indicate more frequently reported concerns.")
            st.caption("This is not a diagnosis. No severity category is assigned.")

            # The supplementary indicator is the notebook's existing research
            # calculation. Keep its original experimental qualification visible.
            st.metric("Supplementary indicator", f"{result['indicator']:.2f} / 100")
            st.caption("Experimental research indicator. Not clinically validated.")

            st.markdown("#### Areas worth paying attention to")
            for item in result["observations"]:
                st.write(f"• {item}")
            st.markdown("#### Suggested next steps")
            for item in result["suggestions"]:
                st.write(f"• {item}")
            st.info("If concerns continue or affect everyday life, consider speaking with a trusted adult or qualified professional.")
        _render_reflection(result["responses"])


@st.cache_resource(show_spinner=False)
def _reflection_model():
    return load_reflection_model(), Lock()


def _render_reflection(responses):
    """Expose the notebook's optional hybrid feature extraction as a prototype."""
    with st.expander("Optional: Tell us what's on your mind"):
        st.caption("You can skip this. Avoid sharing identifying information. This research prototype extracts text features and does not predict a stress category.")
        with st.form("sahaara_reflection_form", clear_on_submit=True):
            reflection = st.text_area("Your thoughts", max_chars=2000, height=120)
            submitted = st.form_submit_button("Process reflection")

        if submitted:
            st.session_state.pop("sahaara_reflection_result", None)
            if not reflection.strip():
                st.info("No reflection provided. This section is optional.")
            else:
                try:
                    with st.spinner("Processing reflection..."):
                        model, lock = _reflection_model()
                        with lock:
                            result = process_reflection(model, responses, reflection)
                    st.session_state["sahaara_reflection_result"] = result
                except Exception:
                    st.error("The text feature extractor is unavailable. Check your runtime and model download access.")

        result = st.session_state.get("sahaara_reflection_result")
        if result:
            st.success("Reflection processed successfully.")
            st.write(f"Text embedding: {result['embedding_shape']}")
            st.write(f"Hybrid representation: {result['hybrid_shape']}")
            st.write(f"All values finite: {result['finite']}")


def _clear_chat():
    # Deleting the namespace clears the original conversation_history list.
    # It does not unload the shared model, so subsequent chats remain fast.
    st.session_state.pop("sahaara_chat_session", None)


def render_chatbot():
    """Connect the existing floating popover to the unchanged chatbot function."""
    st.caption("Student-support companion. Not a therapist or emergency service. If you are in immediate danger, contact local emergency services or a trusted adult.")
    st.caption("Please avoid sharing identifying details. Messages are kept in this website session.")
    st.button("Clear conversation", key="sahaara_clear_chat", on_click=_clear_chat)

    session = st.session_state.get("sahaara_chat_session")
    history = session["conversation_history"] if session else []
    # Display the chatbot's actual original history, rather than maintaining
    # a duplicate conversation list that could become inconsistent.
    with st.container(height=300):
        if not history:
            st.write("What would you like to talk about today?")
        for message in history:
            with st.chat_message(message["role"]):
                st.write(message["content"])

    with st.form("sahaara_chat_form", clear_on_submit=True):
        message = st.text_area("Your message", placeholder="Type your message to SAHAARA...", height=90, max_chars=4000)
        send = st.form_submit_button("Send", use_container_width=True)

    if send and message.strip():
        # Keep a snapshot so an interrupted model request does not leave
        # only the user message inside the original conversation history.
        snapshot = list(history)
        thinking = st.empty()
        thinking.markdown(
            '<div class="sahaara-thinking" role="status"><i></i><i></i><i></i><span>SAHAARA is thinking...</span></div>',
            unsafe_allow_html=True,
        )
        try:
            with st.spinner("First use may require loading the model."):
                if session is None:
                    model, _ = _shared_model()
                    session = chat_session(model)
                    st.session_state["sahaara_chat_session"] = session
                _, lock = _shared_model()
                with lock:
                    # Calls the user's exact function. The prompt, parameters,
                    # response generation and 12-message context are unchanged.
                    session["sahaara_chat"](message.strip())
        except Exception:
            thinking.empty()
            if session:
                session["conversation_history"][:] = snapshot
            st.error("The chatbot could not respond. Check that the Qwen model is available, your GPU/runtime has enough memory, then try again.")
        else:
            thinking.empty()
            st.rerun()


# -------------------- enhancements.py --------------------

import streamlit as st

# Keep the existing theme variables: --bg, --card, --text, --accent and --soft.
# The CSS below operates on the existing interface without replacing it.
MOTION_CSS = """
<style>
@keyframes sahaara-enter {
  from { opacity:.72; transform:translateY(9px); }
  to { opacity:1; transform:translateY(0); }
}
@keyframes sahaara-breathe {
  0%,100% { box-shadow:0 0 0 0 rgba(129,118,158,.14); }
  50% { box-shadow:0 0 0 10px rgba(129,118,158,.05); }
}
@keyframes sahaara-dot {
  0%, 70%, 100% { transform:translateY(0); opacity:.55; }
  35% { transform:translateY(-4px); opacity:1; }
}
/* Slow, subtle entry rather than rapid motion or large movements. */
.hero { animation:sahaara-enter .55s ease-out both; }
[data-testid="stMainBlockContainer"] [data-testid="stVerticalBlockBorderWrapper"],
.block-container [data-testid="stVerticalBlockBorderWrapper"] {
  transition:box-shadow .24s ease, border-color .24s ease;
}
.block-container [data-testid="stVerticalBlockBorderWrapper"]:hover {
  box-shadow:0 8px 22px rgba(76,62,102,.12);
  border-color:var(--accent);
}
.stButton button, .stFormSubmitButton button {
  transition:transform .2s ease, background-color .2s ease, box-shadow .2s ease;
}
.stButton button:not(:disabled):hover, .stFormSubmitButton button:not(:disabled):hover {
  transform:translateY(-2px);
}
[data-testid="stPopover"] > button {
  animation:sahaara-breathe 5s ease-in-out 2;
}
[data-testid="stChatMessage"], [data-testid="stAlert"], .sahaara-result-intro {
  animation:sahaara-enter .4s ease-out both;
}
[data-testid="stProgress"] [role="progressbar"] > div { transition:width .3s ease-out; }
.sahaara-thinking {
  display:flex; align-items:center; gap:5px; padding:8px 0; color:var(--text);
}
.sahaara-thinking i {
  display:inline-block; width:7px; height:7px; border-radius:50%;
  background:var(--accent); animation:sahaara-dot 1.2s ease-in-out infinite;
}
.sahaara-thinking i:nth-child(2) { animation-delay:.15s; }
.sahaara-thinking i:nth-child(3) { animation-delay:.30s; }
.sahaara-thinking span { margin-left:8px; font-size:.86rem; }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration:.001s !important; animation-iteration-count:1 !important;
    transition-duration:.001s !important; scroll-behavior:auto !important;
  }
}
</style>
"""
REDUCED_CSS = """
<style>
*, *::before, *::after {
  animation-duration:.001s !important; animation-iteration-count:1 !important;
  transition-duration:.001s !important; scroll-behavior:auto !important;
}
</style>
"""

# A short, separate HTML component plays the student's chosen local file.
# No local audio file is sent to the server. The browser controls playback.
# This avoids autoplay, external music services, and music downloads.
MUSIC_HTML = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* { box-sizing:border-box; }
body { margin:0; background:transparent; color:inherit; font:13px system-ui,sans-serif; }
.wrap { display:grid; gap:9px; }
label, output, small { color:inherit; }
.file-label { display:block; }
input[type=file] { display:block; width:100%; font:inherit; }
button { background:#66567f; color:white; border:0; border-radius:9px;
  cursor:pointer; padding:9px 12px; font:600 13px system-ui,sans-serif; }
button[disabled] { opacity:.55; cursor:default; }
button:focus-visible, input:focus-visible { outline:2px solid #a99bd5; outline-offset:2px; }
.controls { display:flex; gap:8px; align-items:center; }
#volume { width:100%; accent-color:#81769e; }
#status { min-height:34px; overflow-wrap:anywhere; }
</style>
</head>
<body>
<div class="wrap">
  <label class="file-label">Choose your MP3 or WAV
    <input id="musicFile" type="file" accept="audio/mpeg,audio/wav,audio/x-wav,audio/ogg,audio/mp4,.mp3,.wav,.ogg,.m4a">
  </label>
  <div class="controls">
    <button id="play" type="button" disabled>Play music</button>
    <button id="clear" type="button" disabled>Remove</button>
  </div>
  <label>Volume <output id="volumeText">20%</output>
    <input id="volume" type="range" aria-label="Music volume" min="0" max="100" value="20">
  </label>
  <label><input type="checkbox" id="loop" checked> Repeat music</label>
  <small id="status" role="status">Music is off. Choose a local audio file.</small>
  <audio id="audio" preload="metadata" loop></audio>
</div>
<script>
const audio = document.getElementById('audio');
const file = document.getElementById('musicFile');
const play = document.getElementById('play');
const clear = document.getElementById('clear');
const status = document.getElementById('status');
const volume = document.getElementById('volume');
let fileUrl = null;
// Playback starts quietly, only after the student actively chooses Play.
audio.volume = .2;
function releaseFile() {
  audio.pause();
  audio.removeAttribute('src');
  audio.load();
  if (fileUrl) URL.revokeObjectURL(fileUrl);
  fileUrl = null;
}
file.addEventListener('change', () => {
  releaseFile();
  const chosen = file.files && file.files[0];
  if (!chosen) { play.disabled = true; clear.disabled = true; status.textContent = 'Music is off.'; return; }
  if (chosen.size > 50 * 1024 * 1024) {
    file.value = ''; play.disabled = true; clear.disabled = true;
    status.textContent = 'Please choose an audio file under 50 MB.'; return;
  }
  fileUrl = URL.createObjectURL(chosen);
  audio.src = fileUrl;
  play.disabled = false;
  clear.disabled = false;
  status.textContent = chosen.name + ' is ready.';
});
play.addEventListener('click', async () => {
  if (!audio.paused) { audio.pause(); return; }
  try { await audio.play(); } catch (error) {
    status.textContent = 'This audio could not be played. Try an MP3 or WAV.';
  }
});
audio.addEventListener('play', () => { play.textContent = 'Pause music'; status.textContent = 'Background music is playing.'; });
audio.addEventListener('pause', () => { play.textContent = 'Play music'; if (fileUrl) status.textContent = 'Music paused.'; });
audio.addEventListener('ended', () => { status.textContent = 'Music ended.'; });
clear.addEventListener('click', () => {
  releaseFile(); file.value = ''; play.disabled = true; clear.disabled = true;
  play.textContent = 'Play music'; status.textContent = 'Music is off.';
});
volume.addEventListener('input', () => {
  audio.volume = Number(volume.value)/100;
  document.getElementById('volumeText').value = volume.value + '%';
});
document.getElementById('loop').addEventListener('change', event => { audio.loop = event.target.checked; });
// Follow the selected/OS theme without storing or sending the audio.
document.body.style.color = 'SAHAARA_PLAYER_TEXT';
</script>
</body>
</html>
"""


def render_music_controls():
    """Keep the iframe in a fixed sidebar position across page navigation."""
    st.divider()
    st.markdown("### Background music")
    st.caption("Optional. Choose music from your device and press Play.")
    # Explicit user control is always required. The chosen file is local to
    # the embedded browser component, not the chatbot or website server.
    player_text = "#eae6f2" if st.session_state.get("mode") == "Dark" else "#34304f"
    st.components.v1.html(MUSIC_HTML.replace("SAHAARA_PLAYER_TEXT", player_text), height=240, scrolling=False)
    st.toggle("Reduce animations", key="sahaara_reduce_motion", value=False)


def render_motion_styles():
    """Add theme-compatible motion after the original theme stylesheet."""
    st.markdown(MOTION_CSS, unsafe_allow_html=True)
    if st.session_state.get("sahaara_reduce_motion", False):
        st.markdown(REDUCED_CSS, unsafe_allow_html=True)


GROUND_EXTRA = """
.breath-circle { box-shadow:0 0 0 13px rgba(129,118,158,.12),0 0 0 24px rgba(129,118,158,.07); }
.sense { transition:transform .2s ease,background .2s ease; border:1px solid transparent; }
.sense:hover, .sense:focus-visible { transform:translateY(-3px); background:#ddd3ec; border-color:#81769e; }
@media (max-width:500px) { .ground-grid { grid-template-columns:repeat(3,1fr); } }
@media (prefers-reduced-motion:reduce) {
  *, *::before, *::after { animation-duration:.001s!important;animation-iteration-count:1!important;transition-duration:.001s!important; }
}
"""
GROUND_REDUCED = """
*, *::before, *::after { animation-duration:.001s!important;animation-iteration-count:1!important;transition-duration:.001s!important; }
"""


def enhance_ground(ground_html):
    """Extend the original embedded grounding screen without altering its timer."""
    extra = GROUND_EXTRA
    if st.session_state.get("sahaara_reduce_motion", False):
        extra += GROUND_REDUCED
    return ground_html.replace("</style>", extra + "</style>", 1)


# -------------------- comfort_additions.py --------------------

from urllib.parse import urlparse, parse_qs
import re
import streamlit as st

# Two translucent, slowly moving wave shapes at the bottom of the hero.
# The CSS variables belong to the existing SAHAARA theme; no theme is replaced.
WAVE_CSS = """
<style>
@keyframes sahaara-wave-drift {
  0% { transform:translateX(0); }
  100% { transform:translateX(-50%); }
}
.hero { position:relative; isolation:isolate; overflow:hidden; padding-bottom:42px !important; }
.hero::before, .hero::after {
  content:""; position:absolute; left:0; bottom:0; width:200%; height:80px;
  pointer-events:none; z-index:-1; background-repeat:repeat-x;
  background-size:50% 100%;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 600 100' preserveAspectRatio='none'%3E%3Cpath d='M0 54 Q75 6 150 54 T300 54 T450 54 T600 54 V100 H0Z' fill='%2381769e'/%3E%3C/svg%3E");
  animation:sahaara-wave-drift 20s linear infinite;
  opacity:.12;
}
.hero::after {
  bottom:-9px; opacity:.18; height:67px; animation-duration:28s;
  animation-direction:reverse;
}
.hero h1, .hero p { position:relative; z-index:1; }
@media (prefers-reduced-motion: reduce) {
 .hero::before,.hero::after { animation:none !important; }
}
</style>
"""
NO_WAVES_MOTION = "<style>.hero::before,.hero::after { animation:none !important; }</style>"


def render_wave_styles():
    """Add waves to the existing homepage banner."""
    st.markdown(WAVE_CSS, unsafe_allow_html=True)
    if st.session_state.get("sahaara_reduce_motion", False):
        st.markdown(NO_WAVES_MOTION, unsafe_allow_html=True)


# This visual panel is an original, silent wave animation, rather than a
# third-party recording. It has a pause button and honours reduced motion.
WAVE_PANEL = r"""
<!doctype html><html lang="en"><head><meta charset="utf-8">
<style>
*{box-sizing:border-box}body{margin:0;font:14px system-ui,sans-serif;color:THEME_TEXT}
.panel{border:1px solid THEME_SOFT;border-radius:18px;overflow:hidden;background:THEME_CARD}
.scene{height:150px;position:relative;overflow:hidden;background:linear-gradient(150deg,THEME_SOFT,THEME_CARD)}
.sun{position:absolute;left:calc(50% - 21px);top:22px;width:42px;height:42px;background:THEME_ACCENT;border-radius:50%;opacity:.42}
.wave{position:absolute;width:200%;height:95px;left:0;bottom:0;animation:flow 11s linear infinite}
.wave.two{bottom:-12px;animation-direction:reverse;animation-duration:16s;opacity:.65}
@keyframes flow{to{transform:translateX(-50%)}}
.paused .wave{animation-play-state:paused}
footer{display:flex;align-items:center;justify-content:space-between;padding:10px 14px;gap:10px}
button{background:THEME_ACCENT;color:#fff;border:0;border-radius:9px;padding:8px 12px;font:600 13px system-ui;cursor:pointer}
button:focus-visible{outline:2px solid THEME_TEXT;outline-offset:2px}
@media(prefers-reduced-motion:reduce){.wave{animation:none}}
.reduce .wave{animation:none}
</style></head>
<body><div class="panel REDUCE_CLASS" id="panel">
<div class="scene" aria-hidden="true"><div class="sun"></div>
<svg class="wave" viewBox="0 0 1200 100" preserveAspectRatio="none">
<path d="M0 40 Q75 5 150 40 T300 40 T450 40 T600 40 T750 40 T900 40 T1050 40 T1200 40V100H0Z" fill="THEME_ACCENT" opacity=".30"/>
</svg><svg class="wave two" viewBox="0 0 1200 100" preserveAspectRatio="none">
<path d="M0 25 Q75 55 150 25 T300 25 T450 25 T600 25 T750 25 T900 25 T1050 25 T1200 25V100H0Z" fill="THEME_ACCENT"/>
</svg></div>
<footer><span>Watch the gentle waves.</span><button id="pause" aria-pressed="false">Pause waves</button></footer>
</div><script>
const panel=document.getElementById('panel'),btn=document.getElementById('pause');
if(panel.classList.contains('reduce')||matchMedia('(prefers-reduced-motion: reduce)').matches){btn.textContent='Reduced motion';btn.disabled=true;}
btn.onclick=()=>{const paused=panel.classList.toggle('paused');btn.setAttribute('aria-pressed',String(paused));btn.textContent=paused?'Resume waves':'Pause waves';};
</script></body></html>
"""

# Two newly authored, self-contained games for the prototype. Neither requires
# a player account, score leaderboard, timer, or any external content/assets.
GAMES_HTML = r"""
<!doctype html><html lang="en"><head><meta charset="utf-8">
<style>
*{box-sizing:border-box}
body{margin:0;font:14px system-ui,sans-serif;color:THEME_TEXT}
.wrap{border-radius:16px;padding:12px;background:THEME_CARD;border:1px solid THEME_SOFT}
.tabs{display:flex;gap:7px;margin-bottom:12px}
button{font:inherit;cursor:pointer;border:1px solid THEME_ACCENT;border-radius:10px;padding:8px 12px;background:THEME_CARD;color:THEME_TEXT}
button[aria-pressed=true],.primary{background:THEME_ACCENT;color:#fff}
button:focus-visible{outline:2px solid THEME_ACCENT;outline-offset:2px}
header{display:flex;justify-content:space-between;align-items:center;gap:10px;margin:8px 0}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:9px;padding:10px 0}
.bubble{aspect-ratio:1;border:2px solid THEME_ACCENT;border-radius:50%;background:radial-gradient(circle at 30% 25%,THEME_CARD,THEME_SOFT);font-size:21px;transition:transform .2s,opacity .2s}
.bubble.popped{transform:scale(.8);opacity:.22;border-style:dashed;background:THEME_CARD}
.tile{min-height:65px;font-size:24px;background:THEME_SOFT;transition:transform .18s}
.tile.matched{background:THEME_CARD;border-style:dashed}
.tile:not(:disabled):hover,.bubble:not(:disabled):hover{transform:translateY(-2px)}
.message{min-height:22px;margin:7px 0;color:THEME_TEXT}
[hidden]{display:none!important}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
.reduce *{transition:none!important;animation:none!important}
</style></head><body>
<div class="wrap REDUCE_CLASS"><div class="tabs" aria-label="Mini games">
<button id="bubbleTab" aria-pressed="true">Bubble Pop</button><button id="memoryTab" aria-pressed="false">Memory Match</button>
</div>
<section id="bubbleGame">
  <header><span>Pop the bubbles at your own pace.</span><button id="resetBubbles">Reset</button></header>
  <div class="grid" id="bubbles"></div><div class="message" id="bubbleStatus" role="status">No timer. No rush.</div>
</section>
<section id="memoryGame" hidden>
  <header><span>Find the matching pairs.</span><button id="resetMemory">Reset</button></header>
  <div class="grid" id="tiles"></div><div class="message" id="memoryStatus" role="status">Take your time.</div>
</section></div>
<script>
const byId=id=>document.getElementById(id);
function tab(which){
  const bubble=which==='bubble';
  byId('bubbleGame').hidden=!bubble;byId('memoryGame').hidden=bubble;
  byId('bubbleTab').setAttribute('aria-pressed',String(bubble));byId('memoryTab').setAttribute('aria-pressed',String(!bubble));
}
byId('bubbleTab').onclick=()=>tab('bubble');byId('memoryTab').onclick=()=>tab('memory');
function resetBubbles(){
  const grid=byId('bubbles');grid.replaceChildren();let count=0;
  byId('bubbleStatus').textContent='No timer. No rush.';
  for(let i=0;i<12;i++){
    const b=document.createElement('button');b.className='bubble';b.textContent='✦';b.setAttribute('aria-label','Pop bubble '+(i+1));
    b.onclick=()=>{if(b.disabled)return;b.disabled=true;b.classList.add('popped');b.textContent='';count++;byId('bubbleStatus').textContent=count===12?'A quiet little break. All bubbles popped.':count+' of 12 bubbles popped.';};
    grid.appendChild(b);
  }
}
byId('resetBubbles').onclick=resetBubbles;resetBubbles();
let gameId=0;
function resetMemory(){
  const current=++gameId;const grid=byId('tiles');grid.replaceChildren();
  const symbols=['🌿','☁️','🌸','🌙','🌿','☁️','🌸','🌙'];
  // Shuffle the original tile symbols, without a competitive timer.
  for(let i=symbols.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[symbols[i],symbols[j]]=[symbols[j],symbols[i]];}
  let open=[],matched=0,waiting=false;byId('memoryStatus').textContent='Take your time.';
  symbols.forEach((symbol,index)=>{
    const b=document.createElement('button');b.className='tile';b.textContent='?';b.setAttribute('aria-label','Hidden card '+(index+1));
    b.onclick=()=>{
      if(waiting||b.disabled||open.some(x=>x.element===b))return;
      b.textContent=symbol;b.setAttribute('aria-label',symbol);open.push({element:b,symbol});
      if(open.length===2){
        const [a,c]=open;
        if(a.symbol===c.symbol){
          a.element.disabled=true;c.element.disabled=true;a.element.classList.add('matched');c.element.classList.add('matched');matched++;
          open=[];byId('memoryStatus').textContent=matched===4?'All four pairs found. Nice work.':matched+' of 4 pairs found.';
        }else{
          waiting=true;
          setTimeout(()=>{if(current!==gameId)return;for(const t of open){t.element.textContent='?';t.element.setAttribute('aria-label','Hidden card');}open=[];waiting=false;},650);
        }
      }
    };grid.appendChild(b);
  });
}
byId('resetMemory').onclick=resetMemory;resetMemory();
</script></body></html>
"""


def _themed(html, text, accent, soft, card):
    """Use the original theme palette and optional reduced-motion setting."""
    values = {"THEME_TEXT": text, "THEME_ACCENT": accent, "THEME_SOFT": soft, "THEME_CARD": card,
              "REDUCE_CLASS": "reduce" if st.session_state.get("sahaara_reduce_motion", False) else ""}
    for key, value in values.items():
        html = html.replace(key, value)
    return html


def youtube_video_id(url):
    """Accept only standard YouTube video URLs, not arbitrary HTML/scripts."""
    try:
        parsed = urlparse(url.strip())
        host = (parsed.hostname or "").lower()
        if parsed.scheme != "https":
            return None
        if host in ("youtu.be", "www.youtu.be"):
            vid = parsed.path.strip("/").split("/")[0]
        elif host in ("youtube.com", "www.youtube.com", "m.youtube.com"):
            if parsed.path == "/watch":
                vid = parse_qs(parsed.query).get("v", [""])[0]
            elif parsed.path.startswith(("/embed/", "/shorts/")):
                vid = parsed.path.strip("/").split("/")[1]
            else:
                return None
        else:
            return None
        return vid if re.fullmatch(r"[A-Za-z0-9_-]{11}", vid) else None
    except (ValueError, IndexError):
        return None


def render_comfort_items(text, accent, soft, card):
    """Append new activities below the original SAHAARA reminder card."""
    st.markdown("### Calm waves")
    st.components.v1.html(_themed(WAVE_PANEL, text, accent, soft, card), height=206, scrolling=False)

    st.markdown("### Mini games")
    st.caption("Two gentle activities with no timer.")
    st.components.v1.html(_themed(GAMES_HTML, text, accent, soft, card), height=380, scrolling=True)

    # The source notebook contains no original video IDs. Let the student
    # enter the intended video links rather than inventing or fetching them.
    st.markdown("### Comfort videos")
    st.caption("Add your own YouTube links. Playback starts only when you choose it.")
    st.session_state.setdefault("sahaara_comfort_videos", [])
    with st.form("sahaara_video_add", clear_on_submit=True):
        link = st.text_input("YouTube video URL")
        title = st.text_input("Video title (optional)")
        added = st.form_submit_button("Add video")
    if added:
        vid = youtube_video_id(link)
        if not vid:
            st.warning("Enter a valid HTTPS YouTube video link.")
        elif any(item["id"] == vid for item in st.session_state["sahaara_comfort_videos"]):
            st.info("This video is already in your list.")
        else:
            st.session_state["sahaara_comfort_videos"].append({"id":vid, "title":title.strip() or "Video"})
    for video in st.session_state["sahaara_comfort_videos"]:
        with st.container(border=True):
            st.write(video["title"])
            st.video("https://www.youtube.com/watch?v=" + video["id"])
            if st.button("Remove video", key="sahaara_remove_" + video["id"]):
                st.session_state["sahaara_comfort_videos"] = [v for v in st.session_state["sahaara_comfort_videos"] if v["id"] != video["id"]]
                st.rerun()


# -------------------- Light-mode contrast correction --------------------
# Streamlit's native popover/dropdown components can retain the browser's
# independently selected dark/light theme. Explicit colours for these two
# controls avoid dark-on-dark or pale-on-pale combinations. All the existing
# SAHAARA palettes, dark mode, and UI/AI functionality remain unchanged.
LIGHT_CONTRAST_CSS = """
<style>
/* Keep the existing rose-gold appearance but guarantee a visible selection.
   The sidebar scope limits these rules to the Appearance selector. */
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"],
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div > div {
    background: #F4D8D2 !important;
    border-color: #C98A7E !important;
    color: #3D2426 !important;
    color-scheme: light !important;
}
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] :is(div, span, p, input, [role="combobox"]) {
    color: #3D2426 !important;
    -webkit-text-fill-color: #3D2426 !important;
    caret-color: #3D2426 !important;
}
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] svg {
    color: #6E3F44 !important;
    fill: #6E3F44 !important;
}
[data-testid="stSidebar"] :is([data-testid="stWidgetLabel"], [data-testid="stRadio"]) :is(label, p, span) {
    color: var(--heading) !important;
    -webkit-text-fill-color: var(--heading) !important;
}

/* The dropdown menu is rendered in a separate browser portal, outside the
   sidebar. Target its semantic listbox/menu roles, not generated CSS classes. */
[data-baseweb="popover"]:has([role="listbox"]),
[data-baseweb="popover"]:has([role="listbox"]) > div,
[data-baseweb="popover"]:has([data-baseweb="menu"]),
[data-baseweb="popover"]:has([data-baseweb="menu"]) > div,
[role="listbox"],
[data-baseweb="menu"] {
    background: #F9EAE6 !important;
    color: #3D2426 !important;
    color-scheme: light !important;
}
[role="listbox"] [role="option"],
[data-baseweb="menu"] [role="option"],
[data-baseweb="menu"] li {
    background-color: #F9EAE6 !important;
    color: #3D2426 !important;
    -webkit-text-fill-color: #3D2426 !important;
}
[role="listbox"] [role="option"] *,
[data-baseweb="menu"] [role="option"] *,
[data-baseweb="menu"] li * {
    color: #3D2426 !important;
    -webkit-text-fill-color: #3D2426 !important;
}
[role="listbox"] [role="option"]:hover,
[role="listbox"] [role="option"][aria-selected="true"],
[data-baseweb="menu"] [role="option"]:hover,
[data-baseweb="menu"] [role="option"][aria-selected="true"] {
    background: #EBC4BC !important;
}

/* Chatbot dialog: distinguish it from the selectbox popover. The root and
   nested content must be light even when Streamlit's own theme is dark. */
[data-testid="stPopoverBody"],
[data-baseweb="popover"]:has([data-testid="stPopoverBody"]),
[data-baseweb="popover"]:has([data-testid="stPopoverBody"]) > div,
[data-baseweb="popover"]:has([data-testid="stTextArea"]),
[data-baseweb="popover"]:has([data-testid="stTextArea"]) > div {
    background: var(--card) !important;
    color: var(--heading) !important;
    color-scheme: light !important;
}
[data-testid="stPopoverBody"] :is([data-testid="stVerticalBlockBorderWrapper"], [data-testid="stForm"]),
[data-baseweb="popover"]:has([data-testid="stTextArea"]) :is([data-testid="stVerticalBlockBorderWrapper"], [data-testid="stForm"]) {
    background: var(--card) !important;
    border-color: var(--soft) !important;
}
/* Captions, the chatbot heading, initial welcome text, typing state, and
   messages use the active light theme's darkest readable heading colour. */
[data-testid="stPopoverBody"] :is(h1,h2,h3,h4,p,span,li,label,small,strong,em,pre,code,a),
[data-baseweb="popover"]:has([data-testid="stTextArea"]) :is(h1,h2,h3,h4,p,span,li,label,small,strong,em,pre,code,a),
[data-testid="stChatMessage"] :is(div,p,span,li,strong,em,pre,code,a) {
    color: var(--heading) !important;
    -webkit-text-fill-color: var(--heading) !important;
    opacity: 1 !important;
}
[data-testid="stChatMessage"] {
    background-color: var(--soft) !important;
    border-radius: 12px;
    color: var(--heading) !important;
}
[data-testid="stPopoverBody"] textarea,
[data-baseweb="popover"]:has([data-testid="stTextArea"]) textarea {
    background: var(--card) !important;
    color: var(--heading) !important;
    -webkit-text-fill-color: var(--heading) !important;
    caret-color: var(--heading) !important;
    color-scheme: light !important;
}
[data-testid="stPopoverBody"] textarea::placeholder,
[data-baseweb="popover"]:has([data-testid="stTextArea"]) textarea::placeholder {
    color: #686477 !important;
    -webkit-text-fill-color: #686477 !important;
    opacity: 1 !important;
}
/* Preserve white text on the existing dark-coloured Send/Clear buttons,
   despite the general chatbot text contrast rules. */
[data-testid="stPopoverBody"] button,
[data-testid="stPopoverBody"] button *,
[data-baseweb="popover"]:has([data-testid="stTextArea"]) button,
[data-baseweb="popover"]:has([data-testid="stTextArea"]) button * {
    color: var(--button-text) !important;
    -webkit-text-fill-color: var(--button-text) !important;
}
</style>
"""


def apply_light_contrast():
    """Inject the contrast correction only in SAHAARA's Light display mode."""
    if st.session_state.get("mode") == "Light":
        st.markdown(LIGHT_CONTRAST_CSS, unsafe_allow_html=True)


# The public server does not persist a single shared user's theme to its
# global config.toml. The original per-session theme CSS still renders.
# Only the file-write step is skipped, avoiding cross-user configuration.
def public_interface_source():
    source = build_comfort_source()
    old = 'if not config_path.exists() or config_path.read_text() != desired_cfg:\n    config_path.write_text(desired_cfg)'
    assert source.count(old) == 1, "The theme configuration hook changed."
    source = source.replace(old, "# Theme CSS remains session-local in public hosting.", 1)
    # Apply the contrast correction after the existing theme, animation,
    # and wave CSS. The original source and all backend code are untouched.
    anchor = "render_wave_styles()"
    assert source.count(anchor) == 1
    return source.replace(anchor, anchor + "\napply_light_contrast()", 1)


if __name__ == "__main__":
    # The sole entry point always renders the newest Waves + Comfort Corner
    # version. No legacy app.py, Colab tunnel or notebook file is required.
    exec(compile(public_interface_source(), "<SAHAARA interface>", "exec"), globals())
