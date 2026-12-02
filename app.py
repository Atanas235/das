import streamlit as st

st.title("💬 Моят първи Чатбот")

# Инициализиране на историята на съобщенията в сесията
if "messages" not in st.session_state:
    st.session_state.messages = []

# Показване на предишните съобщения при презареждане
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Поле за въвеждане на съобщение от потребителя
if prompt := st.chat_input("Напиши съобщение..."):
    # Добавяне на потребителското съобщение към историята
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Генериране на отговор от бота
    bot_response = f"Ти каза: {prompt}"

    # Добавяне на отговора на бота към историята
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.markdown(bot_response)
