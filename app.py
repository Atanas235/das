import streamlit as st
from transformers import pipeline

st.title("💬 Умен локален AI Чатбот")

# Зареждане на безплатен локален модел (кешира се, за да не се тегли всеки път)
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")

with st.spinner("Зареждане на AI модела (първия път отнема около минута)..."):
    chatbot = load_model()

# Инициализиране на историята на чата
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "Ти си полезен асистент, който отговаря кратко и ясно на български език."}
    ]

# Показване на съобщенията (без системната инструкция)
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Поле за писане на съобщение
if prompt := st.chat_input("Питай ме каквото искаш..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Генериране на истински AI отговор локално
    with st.chat_message("assistant"):
        with st.spinner("Мисля..."):
            output = chatbot(st.session_state.messages, max_new_tokens=256)
            bot_response = output[0]["generated_text"][-1]["content"]
            st.markdown(bot_response)
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
