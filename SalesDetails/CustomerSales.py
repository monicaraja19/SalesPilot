import streamlit as st
import pandas as pd
from SalesDetails.Sales_Home import home
from SalesDetails.CustomerPayments import customerPayments
from Utility.Styling import apply_tab_style
from Utility.Pagination import paginate_dataframe, render_table_footer
from DatabaseConnection.Sales_Details_Data import get_sales_details
from SalesDetails.AddCustomerSales import addCust

# Function to display Sales Details page
def sales_Details():
    df_all_sales_details, df_sales_details_user, df_branchLocation_sales, df_sales_with_payment_method = get_sales_details()
    st.set_page_config(page_title="SalesPilot Sales Details",layout="wide")
    apply_tab_style()
    tab1, tab2, tab3,tab4 = st.tabs(["🏠Home","📈Customer Sales","💰Customer Payments","🛒Add Customer Sales"])
    with tab1:
        # Display the Home page content
        home()
    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            option = st.selectbox("Select By",options=['Branch Id','Branch Location','Sales Status','Pending Amount','Payment Method'])
        with col2:
            if option == 'Branch Id':
                #Shows Customer Sales details based on Branch Id
                filtered_df = display_branch_details(df_all_sales_details, df_sales_details_user)
            if option == 'Branch Location':
                #shows Customer Sales details based on Branch Location
                filtered_df = display_details_by_branch_location(df_branchLocation_sales)
            if option == 'Sales Status':
                #shows Customer Sales details based on Sales Status
                filtered_df = display_details_by_sales_status(df_all_sales_details, df_sales_details_user)
            if option == 'Pending Amount':
                #shows Customer Sales details based on Pending Amount
                filtered_df = display_details_by_pending_amount(df_all_sales_details, df_sales_details_user)
            if option == 'Payment Method':
                #Show sales along with payment method used
                filtered_df = display_sales_with_pay_method(df_sales_with_payment_method)
        call_pagination(filtered_df,option="branch_id")
    with tab3:
        #Display sales with payment details.
        customerPayments()
    with tab4:
        # Add customer sales to the database
        addCust(df_all_sales_details,df_sales_details_user)

# Function to display branch details based on selected branch id
def display_branch_details(df_all_sales_details, df_sales_details_user):
    st.set_page_config(page_title="SalesPilot Sales Details",layout="wide")
    if st.session_state.role == "Super Admin":
        col1,col2,col3 = st.columns([1,1,2])
        with col1:
            selected_branch_id = st.selectbox("BranchName",options=["ALL"]+list(df_all_sales_details["branch_name"].unique()))
        with col2:
            select_product_name = st.selectbox("ProductName",options=["ALL"]+list(df_all_sales_details["product_name"].sort_values().unique()))
        with col3:
            date_range = st.date_input("Select Date Range",value=(df_all_sales_details["date"].min(),df_all_sales_details["date"].max()))
        if len(date_range) == 2:
            start_date,end_date = date_range
            if selected_branch_id == "ALL" and select_product_name == "ALL" and date_range:
                filtered_df = df_all_sales_details[(df_all_sales_details["date"] >= start_date) & (df_all_sales_details["date"] <= end_date)].sort_values(by = "sale_id")
            elif selected_branch_id == "ALL" and select_product_name != "ALL" and date_range:
                filtered_df = df_all_sales_details[(df_all_sales_details["product_name"] == select_product_name) & (df_all_sales_details["date"] >= start_date) & (df_all_sales_details["date"] <= end_date)].sort_values(by = "sale_id")
            elif selected_branch_id != "ALL" and select_product_name == "ALL" and date_range:
                filtered_df = df_all_sales_details[(df_all_sales_details["branch_name"] == selected_branch_id) & (df_all_sales_details["date"] >= start_date) & (df_all_sales_details["date"] <= end_date)].sort_values(by = "sale_id")
            else:
                filtered_df = df_all_sales_details.query("branch_name == @selected_branch_id and product_name == @select_product_name and date >= @start_date and date <= @end_date").sort_values(by = "sale_id")
        else:
            filtered_df = pd.DataFrame()
            st.write("Please Select Date Range")
    else:
        col1,col2,col3 = st.columns([1,1,2])
        with col1:
            selected_branch_id = st.selectbox("BranchName",options=["ALL"]+list(df_sales_details_user["branch_name"].unique()))
        with col2:
            select_product_name = st.selectbox("ProductName",options=["ALL"]+list(df_sales_details_user["product_name"].sort_values().unique()))
        with col3:
            date_range = st.date_input("Select Date Range",value=(df_sales_details_user["date"].min(),df_sales_details_user["date"].max()))
        if len(date_range) == 2:
            start_date,end_date = date_range
            if selected_branch_id == "ALL" and select_product_name == "ALL" and date_range:
                filtered_df = df_sales_details_user[(df_sales_details_user["date"] >= start_date) & (df_sales_details_user["date"] <= end_date)].sort_values(by = "sale_id")
            elif selected_branch_id == "ALL" and select_product_name != "ALL" and date_range:
                filtered_df = df_sales_details_user[(df_sales_details_user["product_name"] == select_product_name) & (df_sales_details_user["date"] >= start_date) & (df_sales_details_user["date"] <= end_date)].sort_values(by = "sale_id")
            elif selected_branch_id != "ALL" and select_product_name == "ALL" and date_range:
                filtered_df = df_sales_details_user[(df_sales_details_user["branch_name"] == selected_branch_id) & (df_sales_details_user["date"] >= start_date) & (df_sales_details_user["date"] <= end_date)].sort_values(by = "sale_id")
            else:
                filtered_df = df_sales_details_user.query("branch_name == @selected_branch_id and product_name == @select_product_name and date >= @start_date and date <= @end_date").sort_values(by = "sale_id")
        else:
            filtered_df = pd.DataFrame()
            st.write("Please Select Date Range")
    return filtered_df
    
#display sales details based on branch location
def display_details_by_branch_location(df_branchLocation_sales):
    if st.session_state.role == "Super Admin":
        selected_branch_location = st.selectbox("Select Branch Location",options=["ALL"]+list(df_branchLocation_sales["branch_name"].unique()))
        if selected_branch_location == "ALL":
            filtered_df = df_branchLocation_sales
        else:
            filtered_df = df_branchLocation_sales.query("branch_name == @selected_branch_location")
    else:
        selected_branch_name = st.selectbox("Select Branch Name",options=["ALL"]+list(df_branchLocation_sales["branch_name"][df_branchLocation_sales["branch_id"] == st.session_state.branch_id].unique()))
        if selected_branch_name == "ALL":
            filtered_df = df_branchLocation_sales[df_branchLocation_sales["branch_id"] == st.session_state.branch_id]
        else:
            filtered_df = df_branchLocation_sales[df_branchLocation_sales["branch_id"] == st.session_state.branch_id].query("branch_name == @selected_branch_name")
    return filtered_df

#display sales details based on sales status
def display_details_by_sales_status(df_all_sales_details, df_sales_details_user):
    col1, col2 = st.columns(2)
    with col1:
        if st.session_state.role == "Super Admin":
            selected_branch_id = st.selectbox("Select Branch Id",options=["ALL"]+list(df_all_sales_details["branch_id"].unique()))
        else:
            selected_branch_id = st.selectbox("Select Branch Id",options=["ALL"]+list(df_sales_details_user["branch_id"][df_sales_details_user["branch_id"] == st.session_state.branch_id].unique()))
    with col2:
        selected_status = st.selectbox("Select Sales Status",options=["ALL","Open","Close"])
        if st.session_state.role == "Super Admin":
            if selected_branch_id == 'ALL':
                if selected_status == "ALL":
                    filtered_df = df_all_sales_details
                else:
                    filtered_df = df_all_sales_details.query("status == @selected_status")
            else:
                if selected_status == "ALL":
                    filtered_df = df_all_sales_details.query("branch_id == @selected_branch_id")
                else:
                    filtered_df = df_all_sales_details.query("status == @selected_status and branch_id == @selected_branch_id")
        else:
            if selected_status == "ALL":
                filtered_df = df_sales_details_user
            else:
                filtered_df = df_sales_details_user.query("status == @selected_status and branch_id == @selected_branch_id")
    return filtered_df
    
#display sales details based on pending amount
def display_details_by_pending_amount(df_all_sales_details, df_sales_details_user):
    col1, col2 = st.columns([1,3])
    with col1:
        if st.session_state.role == "Super Admin":
            selected_branch_id = st.selectbox("Select Branch Id",options=["ALL"]+list(df_all_sales_details["branch_id"].unique()))
        else:
            selected_branch_id = st.selectbox("Select Branch Id",options=["ALL"]+list(df_sales_details_user["branch_id"][df_sales_details_user["branch_id"] == st.session_state.branch_id].unique()))
    with col2:
        value = st.slider("Select Pending Amount Range",min_value=0, max_value=int(df_all_sales_details["pending_amount"].max()), value=(0,int(df_all_sales_details["pending_amount"].max())), step=100)
        if st.session_state.role == "Super Admin":
            if selected_branch_id == 'ALL':
                filtered_df = df_all_sales_details[df_all_sales_details["pending_amount"].between(value[0], value[1])]
            else:
                filtered_df = df_all_sales_details[(df_all_sales_details["pending_amount"].between(value[0], value[1])) & (df_all_sales_details["branch_id"]==selected_branch_id)]    
        else:
            filtered_df = df_sales_details_user[df_sales_details_user["pending_amount"].between(value[0], value[1])]
    return filtered_df

# Function to display sales with payment method
def display_sales_with_pay_method(df_sales_with_payment_method):
    st.set_page_config(page_title="SalesPilot Sales Details",layout="wide")
    if st.session_state.role == "Super Admin":
        selected_branch_id = st.selectbox("Select Branch Id",options=["ALL"]+list(df_sales_with_payment_method["branch_id"].sort_values().unique()))
        if selected_branch_id == "ALL":
            filtered_df = df_sales_with_payment_method
        else:
            filtered_df = df_sales_with_payment_method.query("branch_id == @selected_branch_id")
    else:
        selected_branch_id = st.selectbox("Select Branch Id",options=["ALL"]+list(df_sales_with_payment_method[df_sales_with_payment_method["branch_id"] == st.session_state.branch_id]["branch_id"].unique()))
        if selected_branch_id == "ALL":
            filtered_df = df_sales_with_payment_method[df_sales_with_payment_method["branch_id"] == st.session_state.branch_id]
        else:
            filtered_df = df_sales_with_payment_method[df_sales_with_payment_method["branch_id"] == st.session_state.branch_id].query("branch_id == @selected_branch_id")
    return filtered_df

# Function to call pagination and display the filtered dataframe for pages of 10 records each
def call_pagination(filtered_df,option):
    if filtered_df.empty:
        st.write("No Sales Records Found.")
    else:
        display_df, current_page, total_pages, start, end, total_rows, page_key = paginate_dataframe(filtered_df,page_size=10,key=f"sales_{option}")
        row_height = 35
        header_height = 38
        dynamic_height = header_height + (len(display_df) * row_height)
        st.dataframe(display_df,
            width = 'stretch',
            hide_index=True,
            height=min(dynamic_height, 600)  # max limit
        )
        render_table_footer(start,end,total_rows,current_page,total_pages,page_key)