import streamlit as st
from BranchDetails.BranchwiseTotalsale import show_branchwise_totalgrosssale
from Utility.Styling import apply_tab_style
from Utility.Pagination import paginate_dataframe, render_table_footer
from BranchDetails.Branch_Home import home
from DatabaseConnection.BranchDetails_Data import get_branches

# Branch Details Page
def view_branches():
    df_SuperAdmin_branches, df_Admin_branches, df_highest_gross_sales = get_branches()
    st.set_page_config(page_title="SalesPilot Branch Details",layout="wide")
    apply_tab_style()
    tab1, tab2, tab3= st.tabs(["🏠Home","🏢Branches","📈Branch Total Sales"])
    with tab1:
        # Display the Home content
        home()
    with tab2:
        # Display the Branches content
        if st.session_state.role == "Super Admin":
            branch_details_SuperAdmin(df_SuperAdmin_branches)
        else:
            branch_details_Admin(df_Admin_branches)
    with tab3:
        #Displays Branch Total Sales content
        show_branchwise_totalgrosssale()

#Branch Details for Super Admin
def branch_details_SuperAdmin(df_SuperAdmin_branches):
    st.set_page_config(page_title="SalesPilot Branch Details",layout="wide")
    col1, col2 = st.columns([1,3])
    with col1:
        selected_branch = st.selectbox("Select Branch",options=["ALL"]+list(df_SuperAdmin_branches["branch_id"].unique()))
    if selected_branch == "ALL":
        filtered_df = df_SuperAdmin_branches
    else:
        filtered_df = df_SuperAdmin_branches.query("branch_id == @selected_branch")
    if filtered_df.empty:
        st.write("No data available.")
    else:
        # Pagination
        display_df, current_page, total_pages, start, end, total_rows, page_key = paginate_dataframe(filtered_df,page_size=10,key=f"branch_{selected_branch}")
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

#Branch Details for Admin
def branch_details_Admin(df_Admin_branches):
    st.set_page_config(page_title="SalesPilot Branch Details",layout="wide")
    col1, col2 = st.columns([1,3])
    with col1:
        selected_branch = st.selectbox("Select Branch",options=["ALL"]+list(df_Admin_branches["branch_id"].unique()))
    if selected_branch == "ALL":
        filtered_df = df_Admin_branches
    else:
        filtered_df = df_Admin_branches.query("branch_id == @selected_branch")
    if filtered_df.empty:
        st.write("No data available.")
    else:
        # Pagination
        display_df, current_page, total_pages, start, end, total_rows, page_key = paginate_dataframe(filtered_df,page_size=10,key=f"branch_{selected_branch}")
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