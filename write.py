import streamlit as st

def main_page():
    st.markdown("# Main Page")
    st.markdown("Welcome to the main page of the app!")
    
def page2():
    st.markdown("# Page 2")
    st.markdown("This is the second page of the app.")
    
def page3():
    st.markdown("# Page 3")
    st.markdown("This is the third page of the app.")

page_names_to_funcs = {
    "Main Page": main_page,
    "Page 2": page2,
    "Page 3": page3,
}

selected_page = st.sidebar.selectbox("Select a page", page_names_to_funcs.keys())
page_names_to_funcs[selected_page]()
