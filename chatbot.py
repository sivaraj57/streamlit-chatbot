import streamlit as st
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# load the env file
load_dotenv(r"C:\Users\kandu\OneDrive\Desktop\pycharm\Chatbot\.env")

st.set_page_config(page_title="Chatbot", page_icon="🤖", layout="centered")
st.title("💬 GenerativeAI Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.0)

user_prompt = st.chat_input("Ask Chatbot...")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    # Convert chat_history into LangChain message objects
    messages = [SystemMessage(content="You are a helpful Assistant")]
    for m in st.session_state.chat_history:
        if m["role"] == "user":
            messages.append(HumanMessage(content=m["content"]))
        elif m["role"] == "assistant":
            messages.append(AIMessage(content=m["content"]))

    # Invoke Groq LLM with proper message objects
    response = llm.invoke(messages)
    assistant_response = response.content

    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)
