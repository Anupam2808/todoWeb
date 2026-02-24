import streamlit as st
import functions

st.title("Todo Web")
st.subheader("Todo Web Application ")
st.write("To app to main your daily todo's")
todos = functions.read_todos()

def add_todo():
    todo1 = st.session_state["new_todo"]+"\n"
    #print(todo1)
    todos.append(todo1)
    functions.write_todos(todos)
    
for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo,key=todo)
    if checkbox:
        #print(checkbox)
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="Enter a ToDo",placeholder="ToDo",on_change=add_todo,key="new_todo")
#st.session_state
