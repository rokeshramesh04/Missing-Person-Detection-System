import html

import streamlit as st


def safe_text(value):
    if value is None or value == "":
        return "-"
    return html.escape(str(value))


def apply_theme():
    st.markdown(
        """
        <style>
        :root {
            --page-bg: #edf3ee;
            --panel: #fffaf0;
            --ink: #211f1b;
            --muted: #6f675d;
            --line: #e2d8c8;
            --teal: #0f766e;
            --red: #be123c;
            --gold: #b45309;
        }

        .stApp {
            background: var(--page-bg);
            color: var(--ink);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #241b2f 0%, #102820 100%);
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }

        [data-testid="stSidebar"] * {
            color: #ffffff;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: #d6d6d6;
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }

        h1, h2, h3 {
            color: var(--ink);
            letter-spacing: 0;
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: #ffffff;
        }

        .portal-header,
        .info-card,
        .case-card,
        .stat-card {
            background: var(--panel);
            border: 1px solid var(--line);
            border-radius: 8px;
            box-shadow: 0 12px 32px rgba(23, 23, 23, 0.08);
        }

        .portal-header {
            background: linear-gradient(135deg, #fffaf0 0%, #e6f4ee 100%);
            border-left: 8px solid var(--teal);
            padding: 1.35rem 1.45rem;
            margin-bottom: 1.35rem;
            position: relative;
            overflow: hidden;
        }

        .portal-header::after {
            content: "";
            position: absolute;
            right: 1.25rem;
            bottom: 0.9rem;
            width: 120px;
            height: 4px;
            border-radius: 8px;
            background: linear-gradient(90deg, #047857, #ca8a04);
            opacity: 0.8;
        }

        .portal-header h1 {
            margin: 0 0 0.25rem 0;
            font-size: 2.15rem;
            font-weight: 800;
        }

        .portal-header p,
        .info-card p {
            margin: 0;
            color: var(--muted);
            font-size: 1rem;
        }

        .current-tab {
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 8px;
            color: #ffffff;
            padding: 0.75rem 0.85rem;
            margin: 0.7rem 0 1rem 0;
            box-shadow: inset 4px 0 0 var(--teal);
        }

        .current-tab span {
            display: block;
            color: #cfd8d6;
            font-size: 0.76rem;
            font-weight: 700;
            margin-bottom: 0.15rem;
            text-transform: uppercase;
        }

        .current-tab strong {
            color: #ffffff;
            font-size: 1rem;
        }

        [data-testid="stSidebar"] [role="radiogroup"] {
            display: grid;
            gap: 0.35rem;
        }

        [data-testid="stSidebar"] [role="radiogroup"] label {
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 8px;
            padding: 0.45rem 0.55rem;
        }

        [data-testid="stSidebar"] [role="radiogroup"] label:hover {
            background: rgba(255, 255, 255, 0.12);
            border-color: rgba(255, 255, 255, 0.16);
        }

        [data-testid="stSidebar"] div[data-baseweb="select"] * {
            color: var(--ink) !important;
        }

        .stat-card,
        .info-card,
        .case-card {
            padding: 1.1rem;
            margin: 0.85rem 0;
            transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
        }

        .stat-card:hover,
        .info-card:hover,
        .case-card:hover {
            transform: translateY(-2px);
            border-color: rgba(15, 118, 110, 0.35);
            box-shadow: 0 16px 38px rgba(23, 23, 23, 0.11);
        }

        .stat-label {
            color: var(--muted);
            font-size: 0.88rem;
            margin-bottom: 0.35rem;
        }

        .stat-value {
            color: var(--ink);
            font-size: 2.25rem;
            font-weight: 800;
            line-height: 1;
        }

        .stat-note {
            color: var(--teal);
            font-size: 0.9rem;
            margin-top: 0.55rem;
        }

        .info-card h3,
        .case-title {
            margin: 0 0 0.4rem 0;
            font-size: 1.2rem;
            font-weight: 800;
        }

        .status-pill {
            display: inline-block;
            border-radius: 8px;
            padding: 0.25rem 0.65rem;
            font-size: 0.82rem;
            font-weight: 700;
            color: #ffffff;
            background: var(--gold);
            box-shadow: inset 0 -1px 0 rgba(0, 0, 0, 0.18);
        }

        .status-found {
            background: var(--teal);
        }

        .detail-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.55rem 1rem;
            margin-top: 0.8rem;
        }

        .detail-item {
            border-top: 1px solid var(--line);
            padding-top: 0.45rem;
        }

        .detail-label {
            color: var(--muted);
            font-size: 0.78rem;
            margin-bottom: 0.1rem;
        }

        .detail-value {
            color: var(--ink);
            font-weight: 650;
            overflow-wrap: anywhere;
        }

        .stButton > button {
            border-radius: 8px;
            border: 1px solid var(--teal);
            background: var(--teal);
            color: #ffffff;
            font-weight: 700;
            min-height: 2.75rem;
            box-shadow: 0 8px 18px rgba(15, 118, 110, 0.18);
        }

        .stButton > button:hover {
            border-color: var(--ink);
            background: #0b5f59;
            color: #ffffff;
            box-shadow: 0 10px 24px rgba(15, 118, 110, 0.26);
            transform: translateY(-1px);
        }

        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div,
        div[data-baseweb="select"] > div {
            border-radius: 8px;
            border-color: var(--line);
            background: #ffffff;
            box-shadow: 0 3px 12px rgba(23, 23, 23, 0.04);
        }

        div[data-baseweb="input"]:focus-within > div,
        div[data-baseweb="textarea"]:focus-within > div,
        div[data-baseweb="select"]:focus-within > div {
            border-color: var(--teal);
            box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.14);
        }

        [data-testid="stImage"] img {
            border-radius: 8px;
            border: 1px solid var(--line);
            box-shadow: 0 10px 24px rgba(23, 23, 23, 0.10);
        }

        .stAlert {
            border-radius: 8px;
        }

        @media (max-width: 700px) {
            .detail-grid {
                grid-template-columns: 1fr;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def page_header(title, subtitle):
    st.markdown(
        f"""
        <div class="portal-header">
            <h1>{safe_text(title)}</h1>
            <p>{safe_text(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def current_tab(name):
    st.sidebar.markdown(
        f"""
        <div class="current-tab">
            <span>You are here</span>
            <strong>{safe_text(name)}</strong>
        </div>
        """,
        unsafe_allow_html=True
    )


def stat_card(label, value, note):
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">{safe_text(label)}</div>
            <div class="stat-value">{safe_text(value)}</div>
            <div class="stat-note">{safe_text(note)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def info_card(title, text):
    st.markdown(
        f"""
        <div class="info-card">
            <h3>{safe_text(title)}</h3>
            <p>{safe_text(text)}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def status_badge(status):
    css_class = "status-pill status-found" if status == "found" else "status-pill"
    label = "Found" if status == "found" else "Missing"
    return f'<span class="{css_class}">{label}</span>'


def case_details(case):
    st.markdown(
        f"""
        <div class="case-card">
            <div class="case-title">{safe_text(case[1])} {status_badge(case[11])}</div>
            <div class="detail-grid">
                <div class="detail-item"><div class="detail-label">Case ID</div><div class="detail-value">{safe_text(case[0])}</div></div>
                <div class="detail-item"><div class="detail-label">Age</div><div class="detail-value">{safe_text(case[2])}</div></div>
                <div class="detail-item"><div class="detail-label">Gender</div><div class="detail-value">{safe_text(case[3])}</div></div>
                <div class="detail-item"><div class="detail-label">City</div><div class="detail-value">{safe_text(case[6])}</div></div>
                <div class="detail-item"><div class="detail-label">Last Seen</div><div class="detail-value">{safe_text(case[5])}</div></div>
                <div class="detail-item"><div class="detail-label">Contact</div><div class="detail-value">{safe_text(case[8])}</div></div>
                <div class="detail-item"><div class="detail-label">Identification Mark</div><div class="detail-value">{safe_text(case[4])}</div></div>
                <div class="detail-item"><div class="detail-label">Description</div><div class="detail-value">{safe_text(case[7])}</div></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
