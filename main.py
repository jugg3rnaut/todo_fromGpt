import streamlit as st
from functions import add_task, edit_task, complete_task, show_tasks

st.set_page_config(page_title="To-Do List", page_icon="📝", layout="centered")
st.title("📝 To-Do List App")

# Load tasks
tasks = show_tasks()

# --- Checkbox selection for tasks ---
selected = []
st.subheader("📋 Current Tasks")
if not tasks:
    st.info("No tasks yet. Add one below!")
else:
    for i, t in enumerate(tasks):
        checked = st.checkbox(
            f"{t['task']} ({'✅ Done' if t['done'] else '🕒 Pending'})",
            key=f"task_{i}"
        )
        if checked:
            selected.append(i)

# --- Action sections ---
st.markdown("---")

col1, col2, col3 = st.columns(3)

# ADD
with col1:
    new_task = st.text_input("➕ Add New Task", key="add_input")
    if st.button("Add Task"):
        if new_task.strip():
            add_task(new_task.strip())
            st.success("Task added successfully! ✅")
            st.rerun()
        else:
            st.warning("Task cannot be empty!")

# EDIT
with col2:
    if len(selected) == 1:
        index = selected[0]
        new_text = st.text_input("✏️ Edit Selected Task", value=tasks[index]["task"], key="edit_input")
        if st.button("Update Task"):
            if new_text.strip():
                edit_task(index, new_text.strip())
                st.success("Task updated successfully! ✏️")
                st.rerun()
            else:
                st.warning("Task cannot be empty.")
    elif st.button("Update Task"):
        st.warning("Please select exactly ONE task to edit.")

# DELETE (Mark Complete)
with col3:
    if st.button("✅ Complete Selected"):
        if not selected:
            st.warning("Please select at least one task.")
        else:
            complete_task(selected)
            st.success("Selected tasks marked complete! ✅")
            st.rerun()
