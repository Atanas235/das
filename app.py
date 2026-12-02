import streamlit as st

st.title("💬 Моят локален Чатбот")

# Инициализиране на историята на съобщенията
if "messages" not in st.session_state:
    st.session_state.messages = []

# Показване на предишните съобщения
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Проста логика за отговори на бота без API ключ
def get_bot_response(user_input):
    user_input = user_input.lower()
    
    if "здравей" in user_input or "привет" in user_input:
        return "Здравей! Как мога да ти помогна днес?"
    elif "как си" in user_input:
        return "Аз съм софтуерен код, така че нямам чувства, но работя перфектно!"
    elif "време" in user_input:
        return "Не мога да проверявам прогнозата за времето в реално време без интернет, но се надявам да е хубаво навън!"
    elif "име" in user_input:
        return "Аз съм твоят прост Streamlit чатбот, създаден на Python."
    else:
        return f"Интересно! Каза: '{user_input}', но аз разбирам само прости команди засега."

# Поле за въвеждане на съобщение
if prompt := st.chat_input("Напиши съобщение..."):
    # Запазване и показване на потребителското съобщение
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Генериране на отговор от бота
    bot_response = get_bot_response(prompt)

    # Запазване и показване на отговора на бота
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.markdown(bot_response)
