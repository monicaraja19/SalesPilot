import streamlit as st
import pandas as pd
from DatabaseConnection.BranchDetails_Data import get_branchwise_totalgrosssale

# Show Branch-wise Total Gross Sales
def show_branchwise_totalgrosssale():
    st.set_page_config(page_title="SalesPilot Branch Details",layout="wide")
    df, df_admin = get_branchwise_totalgrosssale()
    if st.session_state.role == "Super Admin":
        st.markdown("### Branch-wise Total Gross Sales")
        st.dataframe(df)
    else:
        st.markdown("### Total Gross Sales for Your Branches")
        st.dataframe(df_admin)