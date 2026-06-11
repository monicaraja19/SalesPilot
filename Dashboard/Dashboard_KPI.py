import streamlit as st
from Utility.Styling import kpi_card,apply_tab_style
from DatabaseConnection.Dashboard_Data import get_KPI_values_Super_Admin, get_KPI_values_Admin

def show_dashboard():
    st.set_page_config(page_title="SalesPilot Dashboard",layout="wide")
    if st.session_state.role == "Super Admin":
        apply_tab_style()
        tab1, tab2= st.tabs(["🏠Home","🏢Branch"])
        with tab1:
            df_total_gross_sales, df_total_received_amount, df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales,df_user_branches = get_KPI_values_Super_Admin()
            show_dashboard_for_super_admin(df_total_gross_sales, df_total_received_amount, df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales,df_user_branches)
        with tab2:
            df_total_gross_sales, df_total_received_amount, df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales = get_KPI_values_Admin()
            show_dashboard_for_admin(df_total_gross_sales, df_total_received_amount, df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales) 

    else:
        df_total_gross_sales, df_total_received_amount, df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales = get_KPI_values_Admin()
        show_dashboard_for_admin(df_total_gross_sales, df_total_received_amount, df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales)

def show_dashboard_for_super_admin(df_total_gross_sales, df_total_received_amount, df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales,df_user_branches):
    col5, col6 = st.columns(2)
    with col5:
    #6.Calculate the total gross sales across all branches.
        kpi_card("💰Total Gross Sales Across All Branches", f"₹ {df_total_gross_sales.iloc[0]['total_gross_sales']}")
    with col6:
    #10.Find the average gross sales amount.
        kpi_card("📊Average Gross Sales Across All Branches", f"₹ {df_average_gross_sales.iloc[0]['average_gross_sales']}")
    col1, col2 = st.columns(2)
    with col1:
        #7.Calculate the total received amount across all sales.
        kpi_card("💵Total Received Amount Across All Sales", f"₹ {df_total_received_amount.iloc[0]['total_received_amount']}")
    with col2:
        #8.Calculate the total pending amount across all sales.
        kpi_card("⏳Total Pending Amount Across All Sales", f"₹ {df_total_pending_amount.iloc[0]['total_pending_amount']}")
    col3, col4 = st.columns(2)
    with col3:
        #.Count the number of sales with status "Closed".
        kpi_card("✅Total Closed Sales", f"{df_closed_sales.iloc[0]['closed_sales']}")
    with col4:
        #.Count the number of sales with status "Open".
        kpi_card("🔄Total Open Sales", f"{df_open_sales.iloc[0]['open_sales']}")   

def show_dashboard_for_admin(df_total_gross_sales, df_total_received_amount, df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales):
    user_id = st.session_state.user_id
    col5, col6 = st.columns(2)
    with col5:
        kpi_card("💰Total Gross Sales Of Your Branches", f"₹ {df_total_gross_sales.iloc[0]['total_gross_sales']}")
    with col6:
        kpi_card("📊Average Gross Sales Of Your Branches", f"₹ {df_average_gross_sales.iloc[0]['average_gross_sales']}")
    col1, col2 = st.columns(2)
    with col1:
        kpi_card("💵Total Received Amount Of Your Branches", f"₹ {df_total_received_amount.iloc[0]['total_received_amount']}")
    with col2:
        kpi_card("⏳Total Pending Amount Of Your Branches", f"₹ {df_total_pending_amount.iloc[0]['total_pending_amount']}")
    col3, col4 = st.columns(2)
    with col3:
        kpi_card("✅Total Closed Sales", f"{df_closed_sales.iloc[0]['closed_sales']}")
    with col4:
        kpi_card("🔄Total Open Sales", f"{df_open_sales.iloc[0]['open_sales']}")