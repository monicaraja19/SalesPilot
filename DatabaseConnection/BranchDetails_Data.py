from DatabaseConnection.GetDatabase import get_db_connection
import pandas as pd
import streamlit as st

# Home Tab Data Retrieval
def get_details():
    mysql_Connection = get_db_connection()
    #17.Retrieve top 3 highest gross sales for super admin.
    query_top_gross_sales = "select customer_sales.branch_id, sale_id, gross_sales from customer_sales join branches on customer_sales.branch_id = branches.branch_id order by gross_sales desc limit 3"
    df_top_gross_sales = pd.read_sql(query_top_gross_sales, mysql_Connection)
    #Retrieve top 3 highest gross sales for admin.
    query_top_gross_sales_admin = f"select customer_sales.branch_id, sale_id, gross_sales from customer_sales join branches on customer_sales.branch_id = branches.branch_id where customer_sales.branch_id in (select branch_id from users where user_id = '{st.session_state.user_id}') order by gross_sales desc limit 3"
    df_top_gross_sales_admin = pd.read_sql(query_top_gross_sales_admin, mysql_Connection)
    #18.Find the branch with highest total gross sales.
    query_highest_total_gross_sales = "select customer_sales.branch_id, branch_name,branch_admin_name, sum(gross_sales) as total_gross_sales from customer_sales join branches on customer_sales.branch_id = branches.branch_id group by branch_id having total_gross_sales = (select max(total_gross_sales) from (select branch_id, sum(gross_sales) as total_gross_sales from customer_sales group by branch_id) as squery)"
    df_Branch_highest_gross_sales = pd.read_sql(query_highest_total_gross_sales, mysql_Connection)
    mysql_Connection.close()
    return df_top_gross_sales, df_top_gross_sales_admin, df_Branch_highest_gross_sales

# Branch Details Data Retrieval
def get_branches():
    mysql_Connection = get_db_connection()
    #2.Retrieve all records from the branches table.
    SuperAdmin_query = "select * from branches"
    df_SuperAdmin_branches = pd.read_sql(SuperAdmin_query, mysql_Connection)
    # Retieve all records from the branches for particular user.
    query_user = f"select * from branches where branch_id in (select branch_id from users where user_id = '{st.session_state.user_id}')"
    df_Admin_branches = pd.read_sql(query_user, mysql_Connection)
    #18.Find the branchname with highest total gross sales bby joining tables.
    query_highest_total_gross_sales = "select b.branch_id,b.branch_name,b.branch_admin_name,sum(cs.gross_sales) as total_gross_sales from customer_sales cs join branches b ON cs.branch_id = b.branch_id group by b.branch_id, b.branch_name order by total_gross_sales desc limit 1"
    df_highest_gross_sales = pd.read_sql(query_highest_total_gross_sales, mysql_Connection)
    mysql_Connection.close()
    return df_SuperAdmin_branches, df_Admin_branches, df_highest_gross_sales

# get branch-wise total gross sales for super admin and admin
def get_branchwise_totalgrosssale():
   mysql_Connection = get_db_connection()
   #13.Show branch-wise total gross sales (using JOIN & GROUP BY).
   query_for_branchwise_totalgrosssale = "select customer_sales.branch_id, branches.branch_name, sum(gross_sales) as total_gross_sales from customer_sales join branches on customer_sales.branch_id = branches.branch_id group by customer_sales.branch_id"
   df = pd.read_sql(query_for_branchwise_totalgrosssale, mysql_Connection)
   #Total gross sales for the admin branch.
   query_for_totalgrosssale_admin = f"select customer_sales.branch_id, branches.branch_name, sum(gross_sales) as total_gross_sales from customer_sales join branches on customer_sales.branch_id = branches.branch_id where customer_sales.branch_id in (select branch_id from users where user_id = '{st.session_state.user_id}') group by customer_sales.branch_id"
   df_admin = pd.read_sql(query_for_totalgrosssale_admin, mysql_Connection)
   mysql_Connection.close()
   return df, df_admin

#fetch data for branch collection
def df_all_sales_admin_details():
    mysql_Connection = get_db_connection()
    query_for_sales_admin = "select c.*,branch_admin_name from customer_sales c join branches on customer_sales.branch_id = branches.branch_id"
    df = pd.read_sql(query_for_sales_admin, mysql_Connection)
    mysql_Connection.close()
    return df