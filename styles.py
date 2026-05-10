def load_styles(dark_mode=True):
    if dark_mode:
        bg = "#0d1117"
        card_bg = "#161b22"
        text = "#e6edf3"
        subtext = "#8b949e"
        accent = "#1a73e8"
        border = "#30363d"
        btn_bg = "#21262d"
        btn_text = "#e6edf3"
        btn_hover = "#30363d"
        input_bg = "#21262d"
        input_text = "#e6edf3"
        input_border = "#30363d"
        dropdown_bg = "#21262d"
        dropdown_text = "#e6edf3"
        spinner_color = "#1a73e8"
    else:
        bg = "#eef2f7"
        card_bg = "#dde3ed"
        text = "#1a1a2e"
        subtext = "#555555"
        accent = "#1a73e8"
        border = "#c0c8d8"
        btn_bg = "#c8d0e0"
        btn_text = "#1a1a2e"
        btn_hover = "#b0bcd0"
        input_bg = "#d0d8e8"
        input_text = "#1a1a2e"
        input_border = "#c0c8d8"
        dropdown_bg = "#d0d8e8"
        dropdown_text = "#1a1a2e"
        spinner_color = "#1a73e8"

    return f"""
    <style>
        /* Base */
        .stApp {{ background-color: {bg}; color: {text}; }}

        /* Hide streamlit chrome */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        header {{visibility: hidden;}}
        section[data-testid="stSidebar"] {{ display: none; }}
        .block-container {{ padding-top: 1rem !important; }}

        /* Typography */
        .main-title {{ font-size: 2.8rem; font-weight: 800; color: {accent}; }}
        .subtitle {{ font-size: 1.1rem; color: {subtext}; margin-bottom: 1.5rem; }}
        p, h1, h2, h3, h4, h5, h6, li {{ color: {text} !important; }}
        label {{ color: {text} !important; }}
        .stMarkdown {{ color: {text}; }}

        /* Cards */
        .card {{
            background: {card_bg};
            border: 1px solid {border};
            border-radius: 12px;
            padding: 1.2rem;
            margin-bottom: 1rem;
            color: {text};
        }}
        .stat-number {{ font-size: 2rem; font-weight: 700; color: {accent}; }}
        .stat-label {{ font-size: 0.85rem; color: {subtext}; }}
        .tag {{
            display: inline-block;
            background: {accent}33;
            color: {accent};
            border-radius: 20px;
            padding: 2px 10px;
            font-size: 0.8rem;
            margin: 2px;
        }}

        /* All buttons */
        div[data-testid="stButton"] button {{
            background-color: {btn_bg} !important;
            color: {btn_text} !important;
            border: 1px solid {border} !important;
            border-radius: 8px !important;
            font-weight: 500 !important;
            height: 42px !important;
        }}
        div[data-testid="stButton"] button:hover {{
            background-color: {btn_hover} !important;
            color: {btn_text} !important;
        }}

        /* Round toggle button */
        .toggle-btn div[data-testid="stButton"] button {{
            border-radius: 50% !important;
            width: 42px !important;
            height: 42px !important;
            padding: 0 !important;
            font-size: 1.1rem !important;
            min-width: unset !important;
        }}

        /* Textarea */
        textarea,
        div[data-testid="stTextArea"] textarea {{
            background-color: {input_bg} !important;
            color: {input_text} !important;
            border: 1px solid {input_border} !important;
            border-radius: 8px !important;
        }}
        textarea::placeholder {{ color: {subtext} !important; }}
        div[data-testid="stTextArea"] > div,
        div[data-baseweb="textarea"] {{
            background-color: {input_bg} !important;
        }}

        /* Text inputs */
        input[type="text"],
        input[type="number"],
        div[data-baseweb="input"],
        div[data-baseweb="input"] > div {{
            background-color: {input_bg} !important;
            color: {input_text} !important;
        }}

        /* Selectbox trigger */
        div[data-testid="stSelectbox"] > div > div,
        div[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
        div[data-testid="stSelectbox"] div[data-baseweb="select"] > div > div {{
            background-color: {dropdown_bg} !important;
            color: {dropdown_text} !important;
            border: 1px solid {input_border} !important;
        }}
        div[data-testid="stSelectbox"] svg {{ fill: {dropdown_text} !important; }}

        /* Selectbox options list */
        ul[role="listbox"] {{
            background-color: {dropdown_bg} !important;
        }}
        ul[role="listbox"] li {{
            background-color: {dropdown_bg} !important;
            color: {dropdown_text} !important;
        }}
        ul[role="listbox"] li:hover,
        ul[role="listbox"] li[aria-selected="true"] {{
            background-color: {btn_hover} !important;
            color: {dropdown_text} !important;
        }}
        div[data-baseweb="popover"],
        div[data-baseweb="menu"] {{
            background-color: {dropdown_bg} !important;
        }}
        div[data-baseweb="menu"] li {{
            color: {dropdown_text} !important;
            background-color: {dropdown_bg} !important;
        }}
        ul[data-testid="stSelectboxVirtualDropdown"] {{
            background-color: {dropdown_bg} !important;
            color: {dropdown_text} !important;
        }}
        ul[data-testid="stSelectboxVirtualDropdown"] li {{
            background-color: {dropdown_bg} !important;
            color: {dropdown_text} !important;
        }}
        ul[data-testid="stSelectboxVirtualDropdown"] li:hover {{
            background-color: {btn_hover} !important;
        }}

        /* Spinner */
        div[data-testid="stSpinner"] > div {{
            border-top-color: {spinner_color} !important;
            border-color: {spinner_color} transparent transparent transparent !important;
        }}
        div[data-testid="stSpinner"] svg circle {{
            stroke: {spinner_color} !important;
        }}
        .stSpinner > div {{
            border-color: {spinner_color} transparent transparent transparent !important;
        }}
        div[data-testid="stSpinner"] p {{ color: {text} !important; }}

        /* BaseWeb inline spinners */
        div[data-baseweb="spinner"],
        div[data-baseweb="spinner"] > div {{
            border-color: {subtext} transparent transparent transparent !important;
            border-top-color: {subtext} !important;
        }}
        div[data-baseweb="spinner"] svg,
        div[data-baseweb="spinner"] svg circle {{
            stroke: {subtext} !important;
            color: {subtext} !important;
        }}
    </style>
    """