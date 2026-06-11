import streamlit as st
from DatabaseConnection.Sales_Details_Data import get_sales_and_payments
from Utility.Pagination import paginate_dataframe, render_table_footer

# shows sales with total payments received
def customerPayments():
    df_all_sales_payment_details=get_sales_and_payments()
    st.set_page_config(page_title="SalesPilot Sales Details",layout="wide")
    if st.session_state.role == "Super Admin":
        selected_branch_id = st.selectbox("Select Branch Id",options=["ALL"]+list(df_all_sales_payment_details["branch_id"].sort_values().unique()),key="branch_filter")
        if selected_branch_id == 'ALL':
            filtered_df = df_all_sales_payment_details
        else:
            filtered_df = df_all_sales_payment_details.query("branch_id == @selected_branch_id")    
    else:
        st.markdown("### Customer Payments of your Branch")
        user_branch_id = int(st.session_state.branch_id)
        filtered_df = df_all_sales_payment_details.query("branch_id == @user_branch_id")
    if filtered_df.empty:
        st.write("No Sales Records Found.")
    else:
        display_df, current_page, total_pages, start, end, total_rows, page_key = paginate_dataframe(filtered_df,page_size=10,key=f"sales_payments")
        row_height = 35
        header_height = 38
        dynamic_height = header_height + (len(display_df) * row_height)
        st.dataframe(display_df,
            width = 'stretch',
            hide_index=True,
            height=min(dynamic_height, 600)  # max limit
        )
        render_table_footer(start,end,total_rows,current_page,total_pages,page_key)