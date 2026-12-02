import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="Учителски AI Асистент", page_icon="📚", layout="wide")
st.title("📚 Учителски AI Асистент и Чатбот")

# Зареждане на безплатния локален модел
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")

with st.spinner("Зареждане на AI модела..."):
    chatbot = load_model()

# Инициализиране на базата данни в сесията (уроци, ученици, оценки)
if "lessons" not in st.session_state:
    st.session_state.lessons = []
if "students" not in st.session_state:
    st.session_state.students = []
if "grades" not in st.session_state:
    st.session_state.grades = []

# --- СТРАНИЧНО МЕНЮ: ПОМОЩ ЗА УЧИТЕЛИТЕ ---
with st.sidebar:
    st.header("🍎 Учителски панел")
    tab1, tab2, tab3 = st.tabs(["📖 Уроци", "👨‍🎓 Ученици", "📝 Оценки"])

    # 1. Добавяне на уроци
    with tab1:
        st.subheader("Нов урок")
        lesson_subject = st.text_input("Предмет (напр. Математика):")
        lesson_topic = st.text_input("Тема на урока:")
        if st.button("Добави урок"):
            if lesson_subject and lesson_topic:
                st.session_state.lessons.append({"Предмет": lesson_subject, "Тема": lesson_topic})
                st.success("Урокът е добавен!")
            else:
                st.warning("Попълни предмет и тема.")
        
        if st.session_state.lessons:
            st.write("**Добавени уроци:**")
            st.dataframe(st.session_state.lessons, use_container_width=True)

    # 2. Добавяне на ученици
    with tab2:
        st.subheader("Нов ученик")
        student_name = st.text_input("Име на ученика:")
        student_class = st.text_input("Клас (напр. 8А):")
        if st.button("Добави ученик"):
            if student_name and student_class:
                st.session_state.students.append({"Име": student_name, "Клас": student_class})
                st.success("Ученикът е добавен!")
            else:
                st.warning("Попълни име и клас.")

        if st.session_state.students:
            st.write("**Списък с ученици:**")
            st.dataframe(st.session_state.students, use_container_width=True)

    # 3. Добавяне на оценки
    with tab3:
        st.subheader("Въвеждане на оценка")
        if not st.session_state.students:
            st.info("Първо добави поне един ученик в таб 'Ученици'.")
        else:
            student_names = [s["Име"] for s in st.session_state.students]
            selected_student = st.selectbox("Избери ученик:", student_names)
            grade_subject = st.text_input("Предмет за оценката:")
            grade_value = st.selectbox("Оценка:", [2, 3, 4, 5, 6], index=4)
            if st.button("Запиши оценка"):
                if grade_subject:
                    st.session_state.grades.append({
                        "Ученик": selected_student,
                        "Предмет": grade_subject,
                        "Оценка": grade_value
                    })
                    st.success("Оценката е записана!")
                else:
                    st.warning("Въведи предмет.")

        if st.session_state.grades:
            st.write("**Дневник с оценки:**")
            st.dataframe(st.session_state.grades, use_container_width=True)

# --- ОСНОВЕН ПРОЗОРЕЦ: ЧАТБОТ ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Показване на историята на чата
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Поле за въпроси към AI асистента
if prompt := st.chat_input("Попитай AI за учениците, оценките или план за урок..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Създаваме актуален контекст с въведените от учителя данни
    teacher_context = (
        f"Ти си полезен училищен AI асистент на български език. "
        f"Ето актуалните данни на учителя:\n"
        f"- Уроци: {st.session_state.lessons}\n"
        f"- Ученици: {st.session_state.students}\n"
        f"- Оценки: {st.session_state.grades}\n"
        f"Използвай тези данни, за да помагаш с анализи, среден успех или идеи за уроци."
    )

    # Подготвяме съобщенията за модела заедно с контекста
    model_messages = [{"role": "system", "content": teacher_context}] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("Мисля..."):
            output = chatbot(model_messages, max_new_tokens=300)
            bot_response = output[0]["generated_text"][-1]["content"]
            st.markdown(bot_response)
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
