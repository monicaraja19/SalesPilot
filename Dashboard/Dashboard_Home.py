from anyio import Path
import streamlit as st
from streamlit_option_menu import option_menu
from BranchDetails.Branch_Details import view_branches
from Dashboard.Dashboard_KPI import show_dashboard
from Payments.Payments_Home import show_payments
from Summary.SalesSummary import show_summary
from SalesDetails.CustomerSales import sales_Details
from pathlib import Path
from Utility.Styling import dashboard_Home_style

# Dashboard Home Page
def dashboard_page():
    with st.sidebar:
        #Loading the logo
        BASE_DIR = Path(__file__).resolve().parent.parent
        st.image(BASE_DIR / "Assets" / "SalesPilot_logo.png", width=400,output_format="PNG")
        #User name display
        dashboard_Home_style()
        options = ["Dashboard", "Branch Details", "Sales Details", "Payments", "Summary"]
        icons = ["house", "building", "cart-plus", "cash", "bar-chart"]
        menu = option_menu(menu_title= None , options=options,icons=icons,default_index=0,orientation="vertical")
        if st.button("Logout"):
            st.session_state.clear()
            st.rerun()
    if menu == "Dashboard":
        show_dashboard()
    elif menu == "Sales Details":
        sales_Details()
    elif menu == "Branch Details":
        view_branches()
    elif menu == "Payments":
        show_payments()
    elif menu == "Summary":
        show_summary()
       