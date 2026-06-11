
import streamlit as st
import pandas as pd
from Utility.Styling import login_style
from Dashboard.Dashboard_Home import dashboard_page
from DatabaseConnection.GetDatabase import get_db_connection
from pathlib import Path

#---Login page
st.set_page_config(page_title="SalesPilot Login", layout="centered")
#---Initializing session state variables
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "role" not in st.session_state:
    st.session_state.role = ""
if "branch_id" not in st.session_state:
    st.session_state.branch_id = None

#---Function to check user credentials
def check_credentials(username):
    try:
        mysql_Connection = get_db_connection()
        query = "SELECT * FROM users WHERE BINARY username = %s"
        df = pd.read_sql(query, mysql_Connection, params=(username,))
        mysql_Connection.close()    
        return df
    except Exception as e:
        print(e)

#---Function to display login UI
def login_ui():
    st.set_page_config(page_title="SalesPilot Login", layout="centered")
    login_style()
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        BASE_DIR = Path(__file__).resolve().parent.parent
        st.image(BASE_DIR / "SalesPilot" / "Assets" / "SalesPilot_logo.png", width=600)
        st.markdown('<div class="title">Login 🔐</div>', unsafe_allow_html=True)
        with st.container():
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            login_btn = st.button("Sign In")
    return login_btn, username, password

#---Main function to handle login logic
def login():
    #---Login form
    login_btn, username, password = login_ui()
    if login_btn:
        if username and password:
            user_df = check_credentials(username)
            # 1 Checking user existence
            if user_df.empty:
                st.error("Invalid user")
            else:
                # 2 Checking password
                if password == user_df.iloc[0]["password"]:
                    st.success("Login successful!")
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.session_state.user_id = user_df.iloc[0]["user_id"]
                    st.session_state.role = user_df.iloc[0]["role"]
                    st.session_state.branch_id = user_df.iloc[0]["branch_id"]
                    st.rerun()
                else:
                    st.error("Incorrect password")
        else:
            st.warning("Please enter both username and password.")
if __name__ == "__main__":
    if st.session_state.logged_in:
        dashboard_page()
    else:
        login()