import streamlit as st

FOREST = "#245C45"
DARK_FOREST = "#183D30"
SAGE = "#DCE8DC"
PALE_SAGE = "#E2EBDF"
BACKGROUND = "#F6F5F0"
SIDEBAR = "#EEEFE7"
TEXT = "#202820"
MUTED = "#72796F"
BORDER = "#E3E4DA"
SOFT_GREEN = "#92AC8E"
GREEN = "#245C45"
AMBER = "#B77932"


def apply_theme() -> None:
    st.markdown(
        f"""
        <style>
        :root {{
            --pneumo-forest: {FOREST};
            --pneumo-dark-forest: {DARK_FOREST};
            --pneumo-sage: {SAGE};
            --pneumo-pale-sage: {PALE_SAGE};
            --pneumo-bg: {BACKGROUND};
            --pneumo-sidebar: {SIDEBAR};
            --pneumo-text: {TEXT};
            --pneumo-muted: {MUTED};
            --pneumo-border: {BORDER};
            --pneumo-soft-green: {SOFT_GREEN};
            --pneumo-green: {GREEN};
        }}
        .stApp {{ background: var(--pneumo-bg); color: var(--pneumo-text); }}
        [data-testid="stSidebar"] {{ background: var(--pneumo-sidebar); border-right: 1px solid var(--pneumo-border); }}
        [data-testid="stSidebar"] * {{ color: var(--pneumo-text); }}
        [data-testid="stSidebarNav"] {{ padding-top: .55rem; }}
        [data-testid="stSidebarNav"] section {{ gap: .1rem; }}
        [data-testid="stSidebarNav"] div[data-testid="stSidebarNavLink"] {{ border-radius: 9px;
            margin: .12rem 0; min-height: 42px; padding: .55rem .7rem; }}
        [data-testid="stSidebarNav"] div[data-testid="stSidebarNavLink"]:hover {{ background: #E8EEE4; }}
        [data-testid="stSidebarNav"] div[data-testid="stSidebarNavLink"][aria-current="page"] {{
            background: {PALE_SAGE}; border-left: 3px solid {FOREST}; color: {DARK_FOREST}; padding-left: .52rem;
        }}
        [data-testid="stSidebarNav"] div[data-testid="stSidebarNavLink"][aria-current="page"] span {{
            color: {DARK_FOREST}; font-weight: 650;
        }}
        [data-testid="stSidebarNav"] p {{ color: #75839A; font-size: .67rem; font-weight: 750;
            letter-spacing: .12em; margin: 1.15rem .7rem .35rem; text-transform: uppercase; }}
        [data-testid="stSidebar"] hr {{ border-color: #E6EBF2; }}
        [data-testid="stMainBlockContainer"] {{ max-width: 1260px; overflow: visible; padding-top: 2.4rem; }}
        [data-testid="stHeader"] {{ background: transparent; }}
        .stButton > button {{ background: var(--pneumo-forest); border: 1px solid var(--pneumo-forest);
                              border-radius: 8px; color: white; font-weight: 650; min-height: 2.55rem;
                              transition: background .15s ease, border-color .15s ease; }}
        .stButton > button:hover {{ background: var(--pneumo-dark-forest); border-color: var(--pneumo-dark-forest); color: white; }}
        .stButton > button:focus-visible {{ box-shadow: 0 0 0 3px #245C4533; outline: 2px solid {FOREST}; }}
        h1, h2, h3 {{ color: var(--pneumo-text); letter-spacing: -0.025em; }}
        h1 {{ font-size: clamp(2rem, 3vw, 2.8rem) !important; }}
        h2 {{ margin-top: 1.7rem; }}
        .pneumo-brand-lockup {{ align-items: center; display: flex; gap: .6rem; margin: .15rem 0 .1rem; }}
        .pneumo-brand-mark {{ align-items: center; background: var(--pneumo-sage); border: 1px solid #C6D5C4;
                              border-radius: 8px; display: flex; height: 30px; justify-content: center; width: 30px; }}
        .pneumo-brand-mark svg {{ height: 18px; width: 18px; }}
        .pneumo-brand {{ color: var(--pneumo-text); font-size: 1.08rem; font-weight: 750; margin: 0; }}
        .pneumo-brand-sub {{ color: #75839A; font-size: .7rem; margin: .18rem 0 0 2.4rem; letter-spacing: .02em; }}
        .pneumo-status {{ border-top: 1px solid #E6EBF2; color: #75839A; font-size: .7rem;
                          line-height: 1.5; margin-top: 3.2rem; padding: .85rem .1rem 0; }}
        .pneumo-status strong {{ color: #75839A; font-size: .64rem; font-weight: 750; letter-spacing: .1em; }}
        .pneumo-status .status-ready {{ color: var(--pneumo-green); font-weight: 650; }}
        .page-kicker {{ color: var(--pneumo-forest); font-size: .75rem; font-weight: 700;
                        letter-spacing: .12em; text-transform: uppercase; margin-bottom: .3rem; }}
        .header-row {{ align-items: center; display: flex; gap: .75rem; }}
        .prototype-badge {{ background: var(--pneumo-sage); border: 1px solid #C6D5C4;
                            border-radius: 999px; color: var(--pneumo-dark-forest); display: inline-block;
                            font-size: .72rem; font-weight: 700; padding: .3rem .65rem; }}
        .intro-panel {{ border-left: 3px solid var(--pneumo-forest); padding: .2rem 0 .2rem 1rem;
                        margin: 1.2rem 0 1.15rem; }}
        .intro-panel h2 {{ color: var(--pneumo-text); font-size: 1.3rem; margin: 0 0 .45rem; }}
        .intro-panel p {{ color: var(--pneumo-muted); margin: 0 0 1rem; max-width: 620px; line-height: 1.55; }}
        .card {{ background: white; border: 1px solid var(--pneumo-border); border-radius: 9px;
                 padding: 1rem 1.1rem; height: 100%; }}
        .card h3 {{ font-size: 1rem; margin: 0 0 .45rem; }}
        .card p {{ color: var(--pneumo-muted); font-size: .88rem; line-height: 1.55; margin: 0; }}
        .card-icon {{ color: var(--pneumo-forest); font-size: 1.05rem; margin-bottom: .5rem; }}
        .metric-card {{ background: white; border: 1px solid var(--pneumo-border); border-radius: 9px;
                        padding: .9rem 1rem; min-height: 92px; transition: border-color .15s ease; }}
        .metric-card:hover {{ border-color: var(--pneumo-soft-green); }}
        .metric-value {{ color: var(--pneumo-dark-forest); font-size: 1.55rem; font-weight: 750; }}
        .metric-label {{ color: var(--pneumo-muted); font-size: .8rem; margin-top: .2rem; }}
        .result-card {{ background: white; border: 1px solid var(--pneumo-border); border-left: 4px solid var(--pneumo-forest);
                        border-radius: 12px; padding: 1.25rem; }}
        .result-label {{ color: var(--pneumo-muted); font-size: .78rem; text-transform: uppercase;
                         letter-spacing: .1em; font-weight: 700; }}
        .result-value {{ color: var(--pneumo-text); font-size: 1.8rem; font-weight: 750; margin-top: .3rem; }}
        .empty-state {{ background: white; border: 1px dashed #B8C4D6; border-radius: 12px;
                        min-height: 220px; padding: 3.2rem 1.5rem; text-align: center; color: var(--pneumo-muted); }}
        .empty-state-icon {{ color: var(--pneumo-forest); font-size: 2rem; margin-bottom: .5rem; }}
        .workflow-step {{ text-align: center; color: var(--pneumo-muted); font-size: .82rem; }}
        .workflow-icon {{ color: var(--pneumo-forest); font-size: 1.35rem; font-weight: 700; }}
        .notice {{ background: #FBF5EA; border: 1px solid #E8D6B6; border-radius: 8px;
                   color: #6F5317; font-size: .84rem; line-height: 1.5; margin: .55rem 0;
                   padding: .7rem 1rem; }}
        .section-caption {{ color: var(--pneumo-muted); font-size: .84rem; margin: -.7rem 0 1rem; }}
        .progression {{ align-items: center; display: flex; flex-wrap: wrap; gap: .35rem; margin: .8rem 0; }}
        .progression-step {{ background: white; border: 1px solid var(--pneumo-border); border-radius: 8px;
                             color: var(--pneumo-muted); font-size: .78rem; padding: .55rem .7rem; }}
        .progression-step.active {{ background: var(--pneumo-sage); border-color: #B8CDB5; color: var(--pneumo-dark-forest); font-weight: 700; }}
        @media (max-width: 700px) {{
            [data-testid="stMainBlockContainer"] {{ padding: 1.2rem .8rem; }}
            .progression {{ align-items: stretch; flex-direction: column; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def sidebar_brand(model_loaded: bool = False) -> None:
    with st.sidebar:
        status = "Ready for analysis" if model_loaded else "Ready for analysis"
        st.markdown(
            '<div class="pneumo-brand-lockup">'
            '<div class="pneumo-brand-mark"><svg viewBox="0 0 24 24" fill="none" '
            'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            '<path d="M12 4v16M12 8c-2.7-2.4-6-2.1-7.5.4v5.3c1.5-2.1 4.8-2.5 7.5-.2M12 8c2.7-2.4 6-2.1 7.5.4v5.3c-1.5-2.1-4.8-2.5-7.5-.2" '
            'stroke="#245C45" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
            '<circle cx="12" cy="4" r="1.4" fill="#245C45"/></svg></div>'
            '<div class="pneumo-brand">PneumoAI</div></div>'
            '<div class="pneumo-brand-sub">Imaging Research</div>'
            f'<div class="pneumo-status"><strong>E5 RESEARCH MODEL</strong><br>'
            f'Hard-Negative-Aware ViT<br><br><span class="status-ready">● {status}</span></div>',
            unsafe_allow_html=True,
        )


def page_header(kicker: str, title: str, description: str) -> None:
    st.markdown(f'<div class="page-kicker">{kicker}</div>', unsafe_allow_html=True)
    st.title(title)
    st.caption(description)


def metric_card(label: str, value: str) -> None:
    st.markdown(
        f'<div class="metric-card"><div class="metric-value">{value}</div>'
        f'<div class="metric-label">{label}</div></div>',
        unsafe_allow_html=True,
    )


def card(title: str, body: str) -> None:
    st.markdown(
        f'<div class="card"><h3>{title}</h3><p>{body}</p></div>',
        unsafe_allow_html=True,
    )


def icon_card(icon: str, title: str, body: str) -> None:
    st.markdown(
        f'<div class="card"><div class="card-icon">{icon}</div><h3>{title}</h3><p>{body}</p></div>',
        unsafe_allow_html=True,
    )
