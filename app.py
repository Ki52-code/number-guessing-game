import random
import streamlit as st

st.set_page_config(page_title="Guess the Number", page_icon="🎯")

if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 10)
    st.session_state.attempts = 0
    st.session_state.message = ""
    st.session_state.won = False

st.title("🎯 Guess the Number")
st.write("I'm thinking of a number between 1 and 10!")

if not st.session_state.won:
 with st.form("guess_form"):
  guess = st.number_input(
 "Enter your guess:",
  min_value=1,
  max_value=10,
  step=1
  )
  submitted = st.form_submit_button("Check")

 if submitted:
    st.session_state.attempts += 1

    if guess == st.session_state.number:
         st.session_state.message = "Correct! You won! 🎉"
         st.session_state.won = True
    elif guess > st.session_state.number:
        st.session_state.message = "Too high! Try again."
    else:
        st.session_state.message = "Too low! Try again."
if st.session_state.message:
     if st.session_state.won:
         st.success(st.session_state.message)
     else:
         st.info(st.session_state.message)

st.write("Number of guesses:", st.session_state.attempts)

if st.session_state.won:
 if st.button("Play Again"):
  st.session_state.number = random.randint(1, 10)
  st.session_state.attempts = 0
  st.session_state.message = ""
  st.session_state.won = False
  st.rerun()
