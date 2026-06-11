import pandas as pd
from DatabaseConnection.GetDatabase import get_db_connection
import streamlit as st

#Key Performance Indicators (KPIs) for SalesPilot Dashboard
def get_KPI_values_Super_Admin():
    mysql_Connection = get_db_connection()
    branch_id = int(st.session_state.branch_id)
    #Find all branches associated with the Super Admin user
    query_for_user_branches = "select branch_id from branches where branch_id = %s"
    df_user_branches = pd.read_sql(query_for_user_branches, mysql_Connection, params=(branch_id,))
    #6.Calculate the total gross sales across all branches.
    query_for_Total_gross_sales = "select sum(gross_sales) as total_gross_sales from customer_sales"
    df_total_gross_sales = pd.read_sql(query_for_Total_gross_sales, mysql_Connection)
    #7.Calculate the total received amount across all sales.
    query_for_total_received_amount = "select sum(received_amount) as total_received_amount from customer_sales"
    df_total_received_amount = pd.read_sql(query_for_total_received_amount, mysql_Connection)
    #8.Calculate the total pending amount across all sales. 
    query_for_total_pending_amount = "select sum(pending_amount) as total_pending_amount from customer_sales"
    df_total_pending_amount = pd.read_sql(query_for_total_pending_amount, mysql_Connection) 
    #.Count the number of sales with status "Closed". 
    query_for_closed_sales = "select count(*) as closed_sales from customer_sales where status = 'Close'"
    df_closed_sales = pd.read_sql(query_for_closed_sales, mysql_Connection)   
    #.Count the number of sales with status "Open".
    query_for_open_sales = "select count(*) as open_sales from customer_sales where status = 'Open'"
    df_open_sales = pd.read_sql(query_for_open_sales, mysql_Connection)
    #10.Find the average gross sales amount.  
    query_for_average_gross_sales = "select avg(gross_sales) as average_gross_sales from customer_sales"
    df_average_gross_sales = pd.read_sql(query_for_average_gross_sales, mysql_Connection)
    mysql_Connection.close()
    return df_total_gross_sales, df_total_received_amount , df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales, df_user_branches

def get_KPI_values_Admin():
    mysql_Connection = get_db_connection()
    branch_id = int(st.session_state.branch_id)
    #6.Calculate the total gross sales across all branches.
    query_for_Total_gross_sales = "select sum(gross_sales) as total_gross_sales from customer_sales where branch_id in (select branch_id from branches where branch_id = %s)"
    df_total_gross_sales = pd.read_sql(query_for_Total_gross_sales, mysql_Connection, params=(branch_id,))
    #7.Calculate the total received amount across all sales.
    query_for_total_received_amount = "select sum(received_amount) as total_received_amount from customer_sales where branch_id in (select branch_id from branches where branch_id = %s)"
    df_total_received_amount = pd.read_sql(query_for_total_received_amount, mysql_Connection, params=(branch_id,))
    #8.Calculate the total pending amount across all sales. 
    query_for_total_pending_amount = "select sum(pending_amount) as total_pending_amount from customer_sales where branch_id in (select branch_id from branches where branch_id = %s)"
    df_total_pending_amount = pd.read_sql(query_for_total_pending_amount, mysql_Connection, params=(branch_id,)) 
    #.Count the number of sales with status "Closed". 
    query_for_closed_sales = "select count(*) as closed_sales from customer_sales where status = 'Close' and branch_id in (select branch_id from branches where branch_id = %s)"
    df_closed_sales = pd.read_sql(query_for_closed_sales, mysql_Connection, params=(branch_id,))   
    #.Count the number of sales with status "Open".
    query_for_open_sales = "select count(*) as open_sales from customer_sales where status = 'Open' and branch_id in (select branch_id from branches where branch_id = %s)"
    df_open_sales = pd.read_sql(query_for_open_sales, mysql_Connection, params=(branch_id,))
    #10.Find the average gross sales amount.  
    query_for_average_gross_sales = "select avg(gross_sales) as average_gross_sales from customer_sales where branch_id in (select branch_id from branches where branch_id = %s)"
    df_average_gross_sales = pd.read_sql(query_for_average_gross_sales, mysql_Connection, params=(branch_id,))
    mysql_Connection.close()
    return df_total_gross_sales, df_total_received_amount , df_total_pending_amount, df_closed_sales, df_open_sales, df_average_gross_sales