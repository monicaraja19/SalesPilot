import streamlit as st
import pandas  as pd
from DatabaseConnection.Summary_Data import fetch_summary_details,fecthAllData,fecthAggreData,fecthJoinFuncData,fecthsummaryData
from Utility.Styling import apply_tab_style
from Utility.Pagination import paginate_dataframe, render_table_footer

# Summary Home Page
def show_summary():
    st.set_page_config(page_title="SalesPilot Summary",layout="wide")
    df_monthly_summary_Super_admin, df_monthly_summary_Admin = fetch_summary_details()
    if st.session_state.role == "Super Admin":
        apply_tab_style()
        tab1, tab2 ,tab3= st.tabs(["🏠Home","Branch","FAQ"])
        with tab1:
            show_summary_Super_Admin(df_monthly_summary_Super_admin)
        with tab2:
            #show_summary_Admin(df_monthly_summary_super_Admin)
            show_summary_Admin(df_monthly_summary_Super_admin[df_monthly_summary_Super_admin["branch_id"] == int(st.session_state.branch_id)])    
        with tab3:
            #show all query result for assesment purpose
            show_query_result()
    else:
        apply_tab_style()
        tab1,= st.tabs(["🏠Home"])   
        with tab1:
           show_summary_Admin(df_monthly_summary_Admin)
    

# Summary for Super Admin
def show_summary_Super_Admin(df_monthly_summary_Super_admin):
    st.set_page_config(page_title="SalesPilot Summary",layout="wide")
    col1, col2 = st.columns([1,3])
    with col1:
        selected_branch = st.selectbox("Select Branch",options=["ALL"]+list(df_monthly_summary_Super_admin["branch_id"].unique()))
    if selected_branch == "ALL":
        filtered_df = df_monthly_summary_Super_admin
    else:
        filtered_df = df_monthly_summary_Super_admin.query("branch_id == @selected_branch")
    apply_pagination_summary(filtered_df,"Branchsuperadmin")
    

# Summary for Admin
def show_summary_Admin(df_monthly_summary_Admin):
    col1, col2 = st.columns([1,3])
    with col1:
        selected_branch = st.selectbox("Select Branch",options=["ALL"]+list(df_monthly_summary_Admin["branch_id"][df_monthly_summary_Admin["branch_id"] == int(st.session_state.branch_id)].sort_values().unique()))
    if selected_branch == "ALL":
        filtered_df = df_monthly_summary_Admin
    else:
        filtered_df = df_monthly_summary_Admin.query("branch_id == @selected_branch")
    apply_pagination_summary(filtered_df,"Branchadmin")

def apply_pagination_summary(filtered_df,option):
    if filtered_df.empty:
        st.write("No data available.")
    else:
        # Pagination
        display_df, current_page, total_pages, start, end, total_rows, page_key = paginate_dataframe(filtered_df,page_size=10,key=f"{option}")
        row_height = 35
        header_height = 38
        dynamic_height = header_height + (len(display_df) * row_height)
        st.dataframe(display_df,
            use_container_width=True,
            hide_index=True,
            height=min(dynamic_height, 600)  # max limit
        )
        # Pagination Footer
        render_table_footer(start,end,total_rows,current_page,total_pages,page_key)

#shows query result
def show_query_result():
    st.set_page_config(page_title="SalesPilot Summary",layout="wide")
    df_cust_sales,df_branches,df_payment_splits,df_cust_sales_status,df_cust_sales_branch = fecthAllData()
    df_total_gross,df_received_amt,df_pending_amt,df__no_of_sales,df_avg_gross_sales = fecthAggreData()
    df_sales_branchNm,df_sales_paymnt,df_totlgross_branchwise,df_sales_paymntMethod,df_sales_branchAdmin = fecthJoinFuncData()
    df_top3_gross_sale,df_branch_high_gross_sale,df_totl_coln = fecthsummaryData()
    queryList = ["1.Retrieve all records from the customer_sales table.","2.Retrieve all records from the branches table.",
                 "3.Retrieve all records from the payment_splits table.","4.Display all sales with status = 'Open'.","5.Retrieve all sales belonging to the Chennai branch.",
                 "6.Calculate the total gross sales across all branches.","7.Calculate the total received amount across all sales.",
                 "8.Calculate the total pending amount across all sales.","9.Count the total number of sales per branch.","10.Find the average gross sales amount.",
                 "11.Retrieve sales details along with the branch name.","12.Retrieve sales details along with total payment received (using payment_splits).",
                 "13.Show branch-wise total gross sales (using JOIN & GROUP BY).","14.Display sales along with payment method used.",
                 "15.Retrieve sales along with branch admin name.","17.Retrieve top 3 highest gross sales.","18.Find the branch with highest total gross sales.",
                 "20.Calculate payment method-wise total collection (Cash / UPI / Card)."]
    selected_query = st.selectbox("Select Query",options= queryList)
    query_num = int(selected_query.split(".")[0])
    filtered_df = pd.DataFrame()
    if query_num == 1:
        st.write("All records from the customer_sales table.")
        filtered_df=df_cust_sales
    elif query_num == 2:
        st.write("All records from the branches table.")
        filtered_df = df_branches
    elif query_num == 3:
        st.write("All records from the payment_splits table.")
        filtered_df = df_payment_splits
    elif query_num == 4:
        st.write("All sales with status = 'Open'")
        filtered_df = df_cust_sales_status
    elif query_num == 5:
        st.write("All sales belonging to the Chennai branch.")
        filtered_df = df_cust_sales_branch
    elif query_num == 6:
        st.write("Total gross sales across all branches.")
        filtered_df = df_total_gross
    elif query_num == 7:
        st.write("Total received amount across all sales.")
        filtered_df = df_received_amt
    elif query_num == 8:
        st.write("Total pending amount across all sales.")
        filtered_df = df_pending_amt
    elif query_num == 9:
        st.write("Total number of sales per branch.")
        filtered_df= df__no_of_sales
    elif query_num == 10:
        st.write("Average gross sales amount.")
        filtered_df = df_avg_gross_sales
    elif query_num == 11:
        st.write("Sales details along with the branch name.")
        filtered_df = df_sales_branchNm
    elif query_num == 12:
        st.write("Sales details along with total payment received.")
        filtered_df = df_sales_paymnt
    elif query_num == 13:
        st.write("Branch-wise total gross sales.")
        filtered_df = df_totlgross_branchwise
    elif query_num == 14:
        st.write("Sales along with payment method used.")
        filtered_df = df_sales_paymntMethod
    elif query_num == 15:
        st.write("Sales along with branch admin name.")
        filtered_df = df_sales_branchAdmin
    elif query_num == 17:
        st.write("Top 3 highest gross sales.")
        filtered_df = df_top3_gross_sale
    elif query_num == 18:
        st.write("Branch with highest total gross sales.")
        filtered_df = df_branch_high_gross_sale
    elif query_num == 20:
        st.write("Payment method-wise total collection")
        filtered_df = df_totl_coln
    apply_pagination_summary(filtered_df,query_num)    