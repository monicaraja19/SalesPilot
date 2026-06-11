import streamlit as st
from DatabaseConnection.Sales_Details_Data import get_branch_sales
from Utility.Styling import kpi_card   

# Sales Details Home Page
def home():
    df_branch_sales, df_branch_sales_user = get_branch_sales()
    st.set_page_config(page_title="SalesPilot Sales Details",layout="wide")
    if st.session_state.role == "Super Admin":
        col1, col2 = st.columns([1,4])
        with col2:
            st.markdown("### Total Number Of Sales Per Branch")
            st.bar_chart(df_branch_sales.set_index("branch_name")["total_sales"]) 
        with col1:
            kpi_card("Total Number Of Sales At Your Branch", f"{df_branch_sales_user['total_sales'].iloc[0]}")
    else:
        kpi_card("Total Number Of Sales At Your Branch", f"{df_branch_sales_user['total_sales'].iloc[0]}")