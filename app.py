
import streamlit as st
import json
import random
import time

st.set_page_config(page_title="SSC Typing Practice", layout="centered")

st.title("SSC Typing Practice Tool")

st.info("This tool is created for practice and educational purposes only. It is not affiliated with any government organisation.")

# Load passages
with open("passages.json","r") as f:
    passages = json.load(f)

# Session state
if "passage" not in st.session_state:
    st.session_state.passage = random.choice(passages)
    st.session_state.start_time = time.time()
    st.session_state.started = False

def new_passage():
    st.session_state.passage = random.choice(passages)
    st.session_state.start_time = time.time()
    st.session_state.started = False

st.subheader("Typing Passage")

st.write(st.session_state.passage)

if st.button("Load New Passage"):
    new_passage()

typed = st.text_area("Start typing here", height=150)

if typed and not st.session_state.started:
    st.session_state.start_time = time.time()
    st.session_state.started = True

if typed:
    elapsed = time.time() - st.session_state.start_time
    words = len(typed.split())

    if elapsed > 0:
        wpm = round(words / (elapsed/60))
    else:
        wpm = 0

    original = st.session_state.passage
    correct = 0

    for i in range(min(len(typed),len(original))):
        if typed[i] == original[i]:
            correct += 1

    accuracy = round((correct/len(typed))*100,2) if len(typed)>0 else 0

    col1,col2 = st.columns(2)
    col1.metric("Speed (WPM)", wpm)
    col2.metric("Accuracy (%)", accuracy)

st.markdown("---")
st.caption("SSC typing tests usually allow around 5% errors for UR and ~7% for reserved categories depending on exam rules.")
