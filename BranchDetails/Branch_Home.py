import streamlit as st
from Utility.Styling import branch_KPI_style
from DatabaseConnection.GetDatabase import get_db_connection
import pandas as pd
from DatabaseConnection.BranchDetails_Data import get_details

# Branch Home Page
def home():
    st.set_page_config(page_title="SalesPilot Branch Details",layout="wide")
    df_top_gross_sales, df_top_gross_sales_admin, df_Branch_highest_gross_sales = get_details()
    if st.session_state.role == "Super Admin":
        home_super_admin(df_top_gross_sales, df_top_gross_sales_admin, df_Branch_highest_gross_sales)
    else:
        home_admin(df_top_gross_sales_admin)

# Branch Home Page for Super Admin
def home_super_admin(df_top_gross_sales, df_top_gross_sales_admin, df_Branch_highest_gross_sales):
    st.set_page_config(page_title="SalesPilot Branch Details",layout="wide")
    st.markdown("### 🏢 Branch with Highest Total Gross Sales")
    with st.expander("📊 View Branch Details"):
        st.dataframe(df_Branch_highest_gross_sales, use_container_width=True)  
    st.markdown("### 🏆 Top 3 Highest Gross Sales Overall")
    with st.expander("📊 View Branch Details"):
        st.dataframe(df_top_gross_sales, use_container_width=True)
    st.markdown("### 🏆 Top 3 Highest Gross Sales of your branch")
    with st.expander("📊 View Branch Details"):
        st.dataframe(df_top_gross_sales_admin, use_container_width=True)
        
# Branch Home Page for Admin
def home_admin(df_top_gross_sales_admin):
    st.markdown("### 👤 Top 3 Highest Gross Sales of your branch")
    with st.expander("📊 View Branch Details"):
        st.dataframe(df_top_gross_sales_admin, use_container_width=True)
   