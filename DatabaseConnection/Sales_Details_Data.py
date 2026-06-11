from DatabaseConnection.GetDatabase import get_db_connection
import pandas as pd
import streamlit as st

# Function to get branch sales data for Home page
def get_branch_sales():
    mysql_Connection = get_db_connection()
    #9.Count the total number of sales per branch.
    query_branch_sales = "select b.branch_id, b.branch_name, count(*) as total_sales from customer_sales cs join branches b on cs.branch_id = b.branch_id group by cs.branch_id"
    df_branch_sales = pd.read_sql(query_branch_sales, mysql_Connection)
    #Count the total number of sales for your branch.
    query_branch_sales_user = f"select b.branch_id, b.branch_name, count(*) as total_sales from customer_sales cs join branches b on cs.branch_id = b.branch_id where cs.branch_id in (select branch_id from users where user_id = '{st.session_state.user_id}') group by cs.branch_id"
    df_branch_sales_user = pd.read_sql(query_branch_sales_user, mysql_Connection)   
    mysql_Connection.close()
    return df_branch_sales, df_branch_sales_user 

# Function to get sales details data for Sales Details page
def get_sales_details():
    mysql_Connection = get_db_connection()
    #4.#1.Retrieve all records from the customer_sales table.
    query_sales_details = "select c.*,b.branch_name,b.branch_admin_name from customer_sales c join branches b on c.branch_id = b.branch_id  order by c.branch_id"    
    df_all_sales_details = pd.read_sql(query_sales_details, mysql_Connection)
    #Retrieve all records from the customer_sales table for particular user.
    query_sales_details_user = f"select c.*,b.branch_name,b.branch_admin_name from customer_sales c join branches b on c.branch_id = b.branch_id where c.branch_id in (select branch_id from users where user_id = '{st.session_state.user_id}') order by c.branch_id"
    df_sales_details_user = pd.read_sql(query_sales_details_user, mysql_Connection)    
    #5.Retrieve all sales belonging to the Particular branch using JOIN.
    query_branch_sales = "select cs.branch_id, b.branch_name,cs.sale_id,cs.date,cs.name,cs.mobile_number,cs.product_name,cs.gross_sales,cs.received_amount,cs.pending_amount,cs.status from customer_sales cs join branches b on cs.branch_id = b.branch_id"
    df_branchLocation_sales = pd.read_sql(query_branch_sales, mysql_Connection)
    query_sales_with_payment_method = "select c.*,payment_method from customer_sales c join payment_splits p on c.sale_id = p.sale_id"
    df_sales_with_payment_method = pd.read_sql(query_sales_with_payment_method,mysql_Connection)
    mysql_Connection.close()
    return df_all_sales_details, df_sales_details_user, df_branchLocation_sales, df_sales_with_payment_method

# Function to get sales along with paymentsplits
def get_sales_and_payments():
    mysql_Connection = get_db_connection()
    query_sales_payments_details = "select c.*,sum(amount_paid) as total_payment_received from customer_sales c left join payment_splits p on c.sale_id = p.sale_id group by c.sale_id "
    df_sales_payments_details = pd.read_sql(query_sales_payments_details, mysql_Connection)
    query_sales_payments_details = "select c.*,sum(amount_paid) as total_payment_received from customer_sales c join payment_splits p on c.sale_id = p.sale_id group by c.sale_id "
    df_sales_payments_details = pd.read_sql(query_sales_payments_details, mysql_Connection)
    mysql_Connection.close()
    return df_sales_payments_details

#Function to insert new record to customer sales table
def addCustomerSales(BranchId,SalesDate,CustomerName,MobileNumber,ProductName,GrossSales,SalesStatus):
    mysql_Connection = get_db_connection()
    cursor = mysql_Connection.cursor()
    query_to_insert = "insert into customer_sales (branch_id,date,name,mobile_number,product_name,gross_sales,status) values (%s, %s, %s, %s, %s, %s, %s)"
    values=(BranchId,SalesDate,CustomerName,MobileNumber,ProductName,GrossSales,SalesStatus)
    cursor.execute(query_to_insert, values)
    mysql_Connection.commit()
    cursor.close()
    mysql_Connection.close()