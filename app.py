import streamlit as st
from chatbot import VaccinationChatbot

st.set_page_config(
    page_title="Vaccination Records Assistant",
    page_icon="💉",
    layout="centered"
)

st.title("💉 Vaccination Records Assistant")

st.write(
    "Welcome! I can help you check vaccination records "
    "and identify missing record entries."
)

st.info(
    "This application uses synthetic patient data. "
    "Missing entries are flagged for administrative review. "
    "They do not prove that a vaccination was not given."
)

if "bot" not in st.session_state:
    st.session_state.bot = VaccinationChatbot()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! Please enter a patient ID, such as P1001, to begin."
        }
    ]

if st.button("Start New Conversation"):
    st.session_state.bot = VaccinationChatbot()
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "New conversation started. Please enter a patient ID."
        }
    ]
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    response = st.session_state.bot.respond(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    st.rerun()

st.divider()

st.caption(
    "Group 7 | Conversational AI Assignment | Educational Prototype"
)
 
