import streamlit as st
from DatabaseConnection.Sales_Details_Data import addCustomerSales

#function to add customer sales
def addCust(df_all_sales_details,df_sales_details_user):
    if st.session_state.role == "Super Admin":
        fillForm(df_all_sales_details)
    else:
        fillForm(df_sales_details_user)

#function to fill customer sales form
def fillForm(df):
    st.markdown("""
    <style>
    [data-testid="stFormSubmitButton"] button {
        background-color: orange !important;
        color: white !important;
    }
    </style>
    """, unsafe_allow_html=True)
    branch_Dict = {"Chennai" : 1,"Bangalore" : 2,"Hyderabad" : 3,"Delhi" : 4,"Mumbai" : 5,"Pune" : 6,"Kolkata" : 7,"Ahmedabad" : 8}
    with st.form("sales_form"):
        BranchName = st.selectbox("BranchName",df["branch_name"].sort_values().unique())
        SalesDate = st.date_input("Sale Date")
        CustomerName = st.text_input("Customer Name")
        MobileNumber = st.text_input("Mobile Number")
        ProductName = st.text_input("Product Name")
        GrossSales = st.number_input("Gross Sales",min_value=0.0,step=0.01,format="%.2f")
        SalesStatus = st.selectbox("Status",options=["Open","Close"])
        save = st.form_submit_button("ADD")
    if save:
        if not BranchName:
            st.warning("BranchId is required")
        elif not SalesDate:
            st.warning("SalesDate is required")
        elif not CustomerName:
            st.warning("CustomerName is required")
        elif not MobileNumber:
            st.warning("MobileNumber is required")
        elif not ProductName:
            st.warning("ProductName is required")
        elif not GrossSales:
            st.warning("GrossSales is required")
        elif not SalesStatus:
            st.warning("SalesStatus is required")
        else:
            try:
                addCustomerSales(branch_Dict[BranchName],SalesDate,CustomerName,MobileNumber,ProductName,GrossSales,SalesStatus)
                st.success("Sale added successfully")
            except(Exception):
                st.error("Error while adding sale")
            
