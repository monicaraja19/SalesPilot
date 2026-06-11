import streamlit as st

def login_style():
    st.markdown("""
        <style>
        body {
            background-color: #f4f6f9;}
        .login-container {
            background-color: white;
            padding: 40px;
            border-radius: 16px;
            box-shadow: 0px 10px 30px rgba(0,0,0,0.08);
            width: 420px;
            margin: auto;}
        .title {
            text-align: center;
            font-size: 28px;
            font-weight: 700;
            margin-bottom: 20px;
            color: #1f4e79;}
        .subtext {
            text-align: center;
            color: gray;
            margin-bottom: 30px;}
        .stButton>button {
            width: 100%;
            background-color: #1f4e79;
            color: white;
            border-radius: 10px;
            padding: 10px;
            font-size: 16px;}
        .stButton>button:hover {
            background-color: #163a5c;}
        </style>
    """, unsafe_allow_html=True)
# Additional styling for the tabs in the dashboard,branch details and customer details 
def apply_tab_style():
    st.markdown("""
        <style>

        div[data-baseweb="tab-list"]{
            background:#f8fafc;
            padding:8px;
            border-radius:12px;
            box-shadow:0 2px 8px rgba(0,0,0,0.05);
        }

        button[data-baseweb="tab"]{
            font-size:16px !important;
            font-weight:600 !important;
            padding:12px 22px !important;
            border-radius:10px !important;
        }

        button[data-baseweb="tab"][aria-selected="true"]{
            background:white !important;
            color:#2563eb !important;
            box-shadow:0 2px 8px rgba(0,0,0,0.08);
        }

        </style>
        """, unsafe_allow_html=True)
#KPI style for all menu except Dashboard
def branch_KPI_style(title, Value):
    st.markdown(f"""
        <div style="
            background:white;
            padding:20px;
            border-radius:12px;
            box-shadow:0 2px 8px rgba(0,0,0,0.08);
            margin-bottom:15px;">
            <h3>{title}</h3>
            <p>{Value}</p>
        </div>
        """, unsafe_allow_html=True)
#KPI style for only Dashboard menu
def kpi_card(title, value):
    st.markdown(f"""
        <div style="
            background:white;
            padding:25px;
            border-radius:15px;
            border-left:6px solid #3B82F6;
            box-shadow:0 4px 10px rgba(0,0,0,0.08);
            margin-bottom:15px;
        ">
            <div style="font-size:32px;color:#6B7280;">
                {title}
            </div>
            <div style="
                font-size:32px;
                font-weight:bold;
                color:#111827;
                margin-top:10px;
            ">
                {value}
            </div>
        </div>
        """, unsafe_allow_html=True)
# Additional styling for the Home page of the dashboard
def dashboard_Home_style():
    st.markdown(f"""
        <div style="
        background:#FFFFFF;
        border-radius:12px;
        padding:16px;
        border:1px solid #E5E7EB;
        box-shadow:0 2px 8px rgba(0,0,0,0.05);
        margin-bottom:15px;
        ">
        <div style="font-size:20px;color:#374151;">
             👤<b>{st.session_state.username}</b>
        </div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown(f"""
        <div style="
        background:#FFFFFF;
        border-radius:12px;
        padding:16px;
        border:1px solid #E5E7EB;
        box-shadow:0 2px 8px rgba(0,0,0,0.05);
        margin-bottom:15px;
        ">
        <div style="font-size:20px;color:#374151;">
             🧑‍💻<b>Role: {st.session_state.role}</b>
        </div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown(f"""
        <div style="
        background:#FFFFFF;
        border-radius:12px;
        padding:16px;
        border:1px solid #E5E7EB;
        box-shadow:0 2px 8px rgba(0,0,0,0.05);
        margin-bottom:15px;
        ">
        <div style="font-size:20px;color:#374151;">
             🏢<b>BranchId: {st.session_state.branch_id}</b>
        </div>
        </div>
        """, unsafe_allow_html=True)
