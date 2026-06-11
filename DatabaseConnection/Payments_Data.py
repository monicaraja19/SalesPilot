from DatabaseConnection.GetDatabase import get_db_connection    
import pandas as pd
import streamlit as st

# Function to fetch payment details from the database for both Super Admin and Branch users
def fetch_payment_details():
    mysql_Connection = get_db_connection()
    user_id = int(st.session_state.user_id)
    branch_id = int(st.session_state.branch_id)
    #3.Retrieve all records from the payment_splits table.
    query = "select * from payment_splits"
    df_payments = pd.read_sql(query, mysql_Connection)
    #Retrieve all records from the payment_splits table for particular user.
    query_user_payments = "select c.* from payment_splits c join customer_sales on customer_sales.sale_id = c.sale_id where branch_id in (select branch_id from users where user_id = %s)" 
    df_user_payments = pd.read_sql(query_user_payments, mysql_Connection,params=(user_id,))
    #Super Admin Branch
    SuperAdmin_query = "select * from branches"
    df_SuperAdmin_branches = pd.read_sql(SuperAdmin_query, mysql_Connection)
    #query to get payment details for super admin with branch information
    SuperAdmin_payments_query = "select p.*,branch_id from payment_splits p join customer_sales on customer_sales.sale_id = p.sale_id"
    df_SuperAdmin_payments = pd.read_sql(SuperAdmin_payments_query, mysql_Connection)
    #query to get amount received in UPI/CASH/Card for super admin
    query_collection_superadmin = "select sum(received_amount),payment_method from customer_sales c join payment_splits p on c.sale_id = p.sale_id group by payment_method order by payment_method;"
    df_collection_superadmin = pd.read_sql(query_collection_superadmin,mysql_Connection)
    #query to get amount received in UPI/CASH/Card for admin
    query_collection_admin = "select sum(received_amount),payment_method from customer_sales c join payment_splits p on c.sale_id = p.sale_id where branch_id = %s group by payment_method order by payment_method"
    df_collection_admin = pd.read_sql(query_collection_admin,mysql_Connection,params=(branch_id,))
    query_saleid = "select sale_id,branch_id from customer_sales"
    df_all_saleid = pd.read_sql(query_saleid,mysql_Connection)
    mysql_Connection.close()
    return df_payments, df_user_payments, df_SuperAdmin_branches,df_SuperAdmin_payments,df_collection_superadmin,df_collection_admin,df_all_saleid

#Function to insert new record to Payment spplits table
def addPaymentsplits(SaleId,PaymentDate,AmountPaid,PaymentMethod):
    mysql_Connection = get_db_connection()
    cursor = mysql_Connection.cursor()
    query_to_insert = "insert into payment_splits (sale_id,payment_date,amount_paid,payment_method) values (%s, %s, %s, %s)"
    values=(SaleId,PaymentDate,AmountPaid,PaymentMethod)
    cursor.execute(query_to_insert, values)
    mysql_Connection.commit()
    cursor.close()
    mysql_Connection.close()