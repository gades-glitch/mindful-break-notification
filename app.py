import streamlit as st
from datetime import datetime
from dotenv import load_dotenv
import os
import json
from break_agent import MindfulBreakAgent
from scheduler import start_scheduler
from utils.messages import get_random_break_message

load_dotenv()

st.set_page_config(page_title="Mindful Break Mentor", page_icon="🧘", layout="centered")
st.title("🧘 Mindful Break Notification System")
st.markdown("Stay calm and focused throughout your workday 🌿")

agent = MindfulBreakAgent()

if "started" not in st.session_state:
    st.session_state.started = False

name = st.text_input("Enter your name:")
work_hours = st.slider("Set your work duration (hours)", 1, 8, 4)

if st.button("Start Work Session"):
    if name:
        st.session_state.started = True
        st.session_state.start_time = datetime.now()
        st.success(f"Session started for {name} at {st.session_state.start_time.strftime('%H:%M:%S')}")
    else:
        st.warning("Please enter your name before starting.")

if st.session_state.started:
    st.subheader("⏰ Workday in Progress")
    st.write("The system will remind you to take breaks every 2 hours.")
    next_break = agent.get_next_break_time()
    st.info(f"🕒 Next Break Scheduled at: {next_break.strftime('%H:%M:%S')}")

    if st.button("Run Break Agent"):
        message = get_random_break_message()
        result = start_scheduler(agent, message)
        st.success(result)
        st.balloons()

    # ---- Show only latest scheduled log ----
    try:
        with open("data/break_log.json", "r") as f:
            logs = json.load(f)
        if logs:
            latest = logs[-1]
            st.markdown("---")
            st.subheader("🧘 Latest Break Log")
            st.success(f"{latest['scheduled_time']} — {latest['message']}")
        else:
            st.info("No breaks logged yet!")
    except FileNotFoundError:
        st.info("No breaks logged yet!")

    st.markdown("---")
    st.subheader("💬 Motivational Message")
    st.info(get_random_break_message())
