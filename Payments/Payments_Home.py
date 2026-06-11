from click import option
import streamlit as st
from DatabaseConnection.Payments_Data import fetch_payment_details,addPaymentsplits
from Utility.Styling import apply_tab_style
from Utility.Pagination import paginate_dataframe, render_table_footer 
import pandas as pd
from Utility.Styling import kpi_card

# Payments Home Page
def show_payments():
    df_payments,df_user_payments,df_SuperAdmin_branches,df_SuperAdmin_payments,df_collection_superadmin,df_collection_admin,df_all_saleid= fetch_payment_details()
    st.set_page_config(page_title="SalesPilot Payments",layout="wide")
    if st.session_state.role == "Super Admin":
        #Displays payments of all branch and also super admin own branch
        show_payments_Super_Admin(df_payments,df_SuperAdmin_branches,df_SuperAdmin_payments,df_collection_superadmin,df_collection_admin,df_all_saleid)
    else:
        #Display payments of admin branch alone
        show_payments_Admin(df_user_payments,df_collection_admin,df_all_saleid)
    
#shows payments of all branch and also super admin own branch
def show_payments_Super_Admin(df_payments, df_SuperAdmin_branches,df_SuperAdmin_payments,df_collection_superadmin,df_collection_admin,df_all_saleid):
    st.set_page_config(page_title="SalesPilot Payments",layout="wide")
    apply_tab_style()
    tab1, tab2,tab3,tab4= st.tabs(["🏠Home","🌐Overall payments","🏢Branch payments","🛒Add Payment Splits"])
    with tab1:
        st.markdown("## Overall Collection")
        col3,col4,col5 = st.columns(3)
        with col3:
            kpi_card("💵CASH Received", f"₹ {df_collection_superadmin.iloc[1,0]}")
        with col4:
            kpi_card("📱UPI Received", f"₹ {df_collection_superadmin.iloc[2,0]}")
        with col5:
            kpi_card("💳CARD Received", f"₹ {df_collection_superadmin.iloc[0,0]}")
        st.markdown("## Your Branch Collection")
        col6,col7,col8 = st.columns(3)
        with col6:
            kpi_card("💵CASH Received", f"₹ {df_collection_admin.iloc[1,0]}")
        with col7:
            kpi_card("📱UPI Received", f"₹ {df_collection_admin.iloc[2,0]}")
        with col8:
            kpi_card("💳CARD Received", f"₹ {df_collection_admin.iloc[0,0]}")
    with tab2:
        col1,col2= st.columns([1,3])
        with col1:
            selected_branch = st.selectbox("Select Branch",options=["ALL"]+list(df_SuperAdmin_branches["branch_id"].unique()))
            if selected_branch == "ALL":
                filtered_df = df_payments
            else:
                filtered_df = df_SuperAdmin_payments.query("branch_id ==@selected_branch")
        if filtered_df.empty:
                st.write("No Sales Records Found.")
        else:
            #Pagination
            display_df, current_page, total_pages, start, end, total_rows, page_key = paginate_dataframe(filtered_df,page_size=10,key="superadmin payments")
            row_height = 35
            header_height = 38
            dynamic_height = header_height + (len(display_df) * row_height)
            st.dataframe(display_df,
                use_container_width=True,
                hide_index=True,
                height=min(dynamic_height, 600)  # max limit
            )
            #Pagination Footer
            render_table_footer(start,end,total_rows,current_page,total_pages,page_key)
    with tab3:
        st.markdown("### Branch Payment Details") 
        branchId = int(st.session_state.branch_id) 
        filtered_df = df_SuperAdmin_payments[df_SuperAdmin_payments["branch_id"] == st.session_state.branch_id]
        if filtered_df.empty:
            st.write("No Sales Records Found.")
        else:
            #Pagination
            display_df, current_page, total_pages, start, end, total_rows, page_key = paginate_dataframe(filtered_df,page_size=10,key=f"sales_{branchId}")
            row_height = 35
            header_height = 38
            dynamic_height = header_height + (len(display_df) * row_height)
            st.dataframe(display_df,
                use_container_width=True,
                hide_index=True,
                height=min(dynamic_height, 600)  # max limit
            )
            #Pagination Footer
            render_table_footer(start,end,total_rows,current_page,total_pages,page_key)
    with tab4:
        addPayment(df_all_saleid)

#show payments of admin branch alone
def show_payments_Admin(df_user_payments,df_collection_admin,df_all_saleid):
    st.set_page_config(page_title="SalesPilot Payments",layout="wide")
    apply_tab_style()
    tab1,tab2,tab3= st.tabs(["🏠Home","Branch Payments","🛒Add Payment Splits"])   
    with tab2:
        st.markdown("### Branch Payment Details")   
        filtered_df_payments = df_user_payments
        if filtered_df_payments.empty:
            st.write("No Sales Records Found.")
        else:
            #Pagination
            display_df, current_page, total_pages, start, end, total_rows, page_key = paginate_dataframe(filtered_df_payments,page_size=10,key=f"sales_{option}")
            row_height = 35
            header_height = 38
            dynamic_height = header_height + (len(display_df) * row_height)
            st.dataframe(display_df,
                use_container_width=True,
                hide_index=True,
                height=min(dynamic_height, 600)  # max limit
            )
            #Pagination Footer
            render_table_footer(start,end,total_rows,current_page,total_pages,page_key)
    with tab1:
        col1,col2,col3 = st.columns(3)
        with col1:
            kpi_card("💵CASH Received", f"₹ {df_collection_admin.iloc[1,0]}")
        with col2:
            kpi_card("📱UPI Received", f"₹ {df_collection_admin.iloc[2,0]}")
        with col3:
            kpi_card("💳CARD Received", f"₹ {df_collection_admin.iloc[0,0]}")
    with tab3:
        df = df_all_saleid[df_all_saleid["branch_id"] == st.session_state.branch_id]
        addPayment(df)

#function to insert payment splits
def addPayment(df):
    st.markdown("""
    <style>
    [data-testid="stFormSubmitButton"] button {
        background-color: orange !important;
        color: white !important;
    }
    </style>
    """, unsafe_allow_html=True)
    with st.form("payment_form"):
        SaleId = st.selectbox("Sale Id",df["sale_id"].sort_values().unique())
        PaymentDate = st.date_input("Payment Date")
        AmountPaid = st.number_input("Amount Paid",min_value=0.0,step=0.01,format="%.2f")
        PaymentMethod = st.selectbox("Status",options=["Cash","Card","UPI"])
        save = st.form_submit_button("ADD")
    if save:
        if not SaleId:
            st.warning("BranchId is required")
        elif not PaymentDate:
            st.warning("SalesDate is required")
        elif not AmountPaid:
            st.warning("CustomerName is required")
        elif not PaymentMethod:
            st.warning("MobileNumber is required")
        else:
            try:
                addPaymentsplits(SaleId,PaymentDate,AmountPaid,PaymentMethod)
                st.success("Sale added successfully")
            except(Exception):
                st.error("Error while adding sale")
            
