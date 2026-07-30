from dotenv import load_dotenv
import streamlit as st

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage

# Load environment variables
load_dotenv()

# ------------------ Page Configuration ------------------
st.set_page_config(
    page_title="LangChain Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ------------------ Custom CSS ------------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(to bottom right, #0f172a, #1e293b);
    }

    .main-title {
        text-align: center;
        color: white;
        font-size: 40px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        color: #cbd5e1;
        margin-bottom: 30px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>🤖 LangChain AI Chatbot</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Powered by LangChain + OpenAI + Streamlit</div>", unsafe_allow_html=True)

# ------------------ Initialize Model ------------------
chat_model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{question}"),
    ]
)

chatbot_chain = prompt_template | chat_model | StrOutputParser()

# ------------------ Chat History ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for chat_msg in st.session_state.messages:
    with st.chat_message(chat_msg["role"]):
        st.markdown(chat_msg["content"])

# ------------------ Chat Input ------------------
user_input = st.chat_input("Ask me anything...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Build LangChain history from prior turns (excluding the message just added)
    chat_history = [
        HumanMessage(content=msg["content"]) if msg["role"] == "user" else AIMessage(content=msg["content"])
        for msg in st.session_state.messages[:-1]
    ]

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = chatbot_chain.invoke({"question": user_input, "history": chat_history})
            except Exception as error:
                response = f"Sorry, something went wrong: {error}"

            st.markdown(response)

    # Save response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )