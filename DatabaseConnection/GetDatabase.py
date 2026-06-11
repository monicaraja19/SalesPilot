import mysql.connector as mysql


def get_db_connection():
    try:
        mysql_Connection = mysql.connect(
            host="localhost",
            user="root",
            password="123456",
            database="salespilot_db",
            autocommit=False
        )
        return mysql_Connection
    except Exception as e:{
        print(e)
    }