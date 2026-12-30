from __future__ import annotations

from dataclasses import dataclass
import streamlit as st


@dataclass
class DemoTask:
    id: int
    title: str
    done: bool = False


st.set_page_config(page_title="Task Tracker UI", page_icon="✅")
st.title("Task Tracker — Streamlit UI")
st.caption("UI branch demo app. Connect to TaskService from the `backend` branch for persistence.")

if "demo_tasks" not in st.session_state:
    st.session_state.demo_tasks = [
        DemoTask(id=1, title="Set up backend branch", done=True),
        DemoTask(id=2, title="Build Streamlit interface", done=False),
    ]

with st.form("add_task_form", clear_on_submit=True):
    new_title = st.text_input("New task", placeholder="e.g., Write unit tests")
    submitted = st.form_submit_button("Add Task")
    if submitted and new_title.strip():
        next_id = max((t.id for t in st.session_state.demo_tasks), default=0) + 1
        st.session_state.demo_tasks.append(DemoTask(id=next_id, title=new_title.strip(), done=False))
        st.rerun()

st.subheader("Tasks")
for task in st.session_state.demo_tasks:
    col1, col2 = st.columns([0.85, 0.15])
    with col1:
        checked = st.checkbox(task.title, value=task.done, key=f"task_{task.id}")
        task.done = checked
    with col2:
        if st.button("Delete", key=f"del_{task.id}"):
            st.session_state.demo_tasks = [t for t in st.session_state.demo_tasks if t.id != task.id]
            st.rerun()
