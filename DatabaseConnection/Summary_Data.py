from DatabaseConnection.GetDatabase import get_db_connection
import pandas as pd
import streamlit as st

#fetch summary details for both Super Admin and admin users
def fetch_summary_details():
    mysql_Connection = get_db_connection()
    #19.Retrieve monthly sales summary (group by month & year).
    query_monthly_summary_Super_admin ="""select branch_id, date_format(date, '%Y-%m') as month_year, count(*) as total_sales, sum(gross_sales) as total_gross_sales, 
    sum(received_amount) as total_received, sum(pending_amount) as total_pending,
    sum(case when status = 'Open' then 1 else 0 end) as open_sales,
    sum(case when status = 'Close' then 1 else 0 end) as closed_sales from customer_sales group by branch_id, date_format(date, '%Y-%m') order by branch_id, month_year;"""
    df_monthly_summary_Super_admin = pd.read_sql(query_monthly_summary_Super_admin, mysql_Connection)
    #Retrieve monthly sales summary for admin (group by month & year).
    query_monthly_summary_Admin ="""select branch_id, date_format(date, '%Y-%m') as month_year, count(*) as total_sales, sum(gross_sales) as total_gross_sales, 
    sum(received_amount) as total_received, sum(pending_amount) as total_pending,
    sum(case when status = 'Open' then 1 else 0 end) as open_sales,
    sum(case when status = 'Close' then 1 else 0 end) as closed_sales from customer_sales 
    where branch_id = %s group by branch_id, date_format(date, '%Y-%m') order by branch_id, month_year;"""
    df_monthly_summary_Admin = pd.read_sql(query_monthly_summary_Admin, mysql_Connection, params=(int(st.session_state.branch_id),))
    mysql_Connection.close()
    return df_monthly_summary_Super_admin, df_monthly_summary_Admin

#superAdmin only
#fetch 1-5 query result
def fecthAllData():
    mysql_Connection = get_db_connection()
    #1.Retrieve all records from the customer_sales table.
    query_cust_sales = "select * from customer_sales"
    df_cust_sales = pd.read_sql(query_cust_sales, mysql_Connection)
    #2.Retrieve all records from the branches table.
    query_branches = "select * from branches"
    df_branches = pd.read_sql(query_branches, mysql_Connection)
    #3.Retrieve all records from the payment_splits table.
    query_payment_splits = "select * from payment_splits"
    df_payment_splits = pd.read_sql(query_payment_splits, mysql_Connection)
    #4.Display all sales with status = 'Open'.
    query_cust_sales_status = "select * from customer_sales where status = 'Open'"
    df_cust_sales_status = pd.read_sql(query_cust_sales_status, mysql_Connection)
    #5.Retrieve all sales belonging to the Chennai branch.
    query_cust_sales_branch = "select c.* from customer_sales c join branches b on c.branch_id = b.branch_id where branch_name = 'Chennai' order by sale_id"
    df_cust_sales_branch = pd.read_sql(query_cust_sales_branch, mysql_Connection)
    mysql_Connection.close()
    return df_cust_sales,df_branches,df_payment_splits,df_cust_sales_status,df_cust_sales_branch

#superAdmin only
#fetch 5-10 query result
def fecthAggreData():
    mysql_Connection = get_db_connection()
    #6.Calculate the total gross sales across all branches.
    query_total_gross = "select sum(gross_sales) as total_gross_sales from customer_sales"
    df_total_gross = pd.read_sql(query_total_gross, mysql_Connection)
    #7.Calculate the total received amount across all sales.
    query_received_amt = "select sum(received_amount) as total_received_amount from customer_sales"
    df_received_amt = pd.read_sql(query_received_amt, mysql_Connection)
    #8.Calculate the total pending amount across all sales.
    query_pending_amt = "select sum(pending_amount) as total_received_amount from customer_sales"
    df_pending_amt = pd.read_sql(query_pending_amt, mysql_Connection)
    #9.Count the total number of sales per branch.
    query_no_of_sales = "select b.*,count(sale_id) as total_number_of_sales from customer_sales c join branches b on c.branch_id = b.branch_id group by c.branch_id order by branch_id"
    df__no_of_sales = pd.read_sql(query_no_of_sales, mysql_Connection)
    #10.Find the average gross sales amount.
    query_avg_gross_sales = "select avg(gross_sales) as average_gross_sales from customer_sales"
    df_avg_gross_sales = pd.read_sql(query_avg_gross_sales, mysql_Connection)
    mysql_Connection.close()
    return df_total_gross,df_received_amt,df_pending_amt,df__no_of_sales,df_avg_gross_sales

#superAdmin only
#fetch 10-15 query result
def fecthJoinFuncData():
    mysql_Connection = get_db_connection()
    #11.Retrieve sales details along with the branch name.
    query_sales_branchNm = "select sale_id,c.branch_id,branch_name,date,name,mobile_number,product_name,gross_sales,received_amount,pending_amount,status from customer_sales c join branches b on c.branch_id = b.branch_id order by sale_id"
    df_sales_branchNm = pd.read_sql(query_sales_branchNm, mysql_Connection)
    #12.Retrieve sales details along with total payment received (using payment_splits).
    query_sales_paymnt = "select c.*,sum(amount_paid) total_payment_received from customer_sales c left join payment_splits p on c.sale_id = p.sale_id group by c.sale_id"
    df_sales_paymnt = pd.read_sql(query_sales_paymnt, mysql_Connection)
    #13.Show branch-wise total gross sales (using JOIN & GROUP BY).
    query_totlgross_branchwise = "select b.*,sum(c.gross_sales) as total_gross_sales from customer_sales c join branches b on c.branch_id = b.branch_id group by c.branch_id order by branch_id"
    df_totlgross_branchwise = pd.read_sql(query_totlgross_branchwise, mysql_Connection)
    #14.Display sales along with payment method used.
    query_sales_paymntMethod = "select c.*,p.amount_paid,p.payment_method from customer_sales c join payment_splits p on c.sale_id = p.sale_id"
    df_sales_paymntMethod = pd.read_sql(query_sales_paymntMethod, mysql_Connection)
    #15.Retrieve sales along with branch admin name.
    query_sales_branchAdmin = "select sale_id,c.branch_id,branch_admin_name,date,name,mobile_number,product_name,gross_sales,received_amount,pending_amount,status from customer_sales c join branches b on c.branch_id = b.branch_id order by sale_id"
    df_sales_branchAdmin = pd.read_sql(query_sales_branchAdmin, mysql_Connection)
    mysql_Connection.close()
    return df_sales_branchNm,df_sales_paymnt,df_totlgross_branchwise,df_sales_paymntMethod,df_sales_branchAdmin

#superAdmin only
#fetch 17,18,20 query result
def fecthsummaryData():
    mysql_Connection = get_db_connection()
    #17.Retrieve top 3 highest gross sales.
    query_top3_gross_sale = "select sale_id,c.branch_id,branch_name,gross_sales from customer_sales c join branches b on b.branch_id = c.branch_id order by gross_sales desc limit 3"
    df_top3_gross_sale= pd.read_sql(query_top3_gross_sale, mysql_Connection)
    #18.Find the branch with highest total gross sales.
    query_branch_high_gross_sale = "select b.branch_id,b.branch_name,b.branch_admin_name,sum(cs.gross_sales) as total_gross_sales from customer_sales cs join branches b on cs.branch_id = b.branch_id group by cs.branch_id order by total_gross_sales desc limit 1"
    df_branch_high_gross_sale = pd.read_sql(query_branch_high_gross_sale, mysql_Connection)
    #20.Calculate payment method-wise total collection (Cash / UPI / Card).
    query_totl_coln = "select payment_method,sum(received_amount) as total_received_amount from customer_sales c  join payment_splits p on c.sale_id = p.sale_id group by payment_method order by payment_method;"
    df_totl_coln = pd.read_sql(query_totl_coln, mysql_Connection)
    mysql_Connection.close()
    return df_top3_gross_sale,df_branch_high_gross_sale,df_totl_coln