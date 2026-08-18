import streamlit as st

def new_todo():
    print(st.session_state["blue"])

st.title("ToDo")
st.subheader("sdfsdfsdf")
st.write("text adaafsafsaf")

st.checkbox("buy green", key="green")
st.checkbox("buy blue", on_change=new_todo, key='blue')


st.text_input(label="Enter your name", placeholder="Enter your name", on_change=new_todo, key='todo')
print("hello")

if st.session_state["blue"]:
    print("DD")
    st.rerun()



st.session_state