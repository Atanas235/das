import streamlit as st
from transformers import pipeline

# Конфигурация на страницата
st.set_page_config(
    page_title="Учителски AI Асистент Pro",
    page_icon="🎓",
    layout="wide"
)

# Зареждане на безплатния локален модел
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")

with st.spinner("Зареждане на AI модела... Моля, изчакай няколко секунди."):
    chatbot = load_model()

# Инициализиране на базата данни с примерни данни, за да изглежда богато от старта
if "lessons" not in st.session_state:
    st.session_state.lessons = [
        {"Предмет": "Математика", "Тема": "Квадратни уравнения"},
        {"Предмет": "БЕЛ", "Тема": "Сложни изречения"},
        {"Предмет": "История", "Тема": "Древна Гърция"},
        {"Предмет": "Информатика", "Тема": "Основи на Python"},
        {"Предмет": "Английски език", "Тема": "Present Perfect Tense"}
    ]

if "students" not in st.session_state:
    st.session_state.students = [
        {"Име": "Иван Петров", "Клас": "8А"},
        {"Име": "Мария Георгиева", "Клас": "8А"},
        {"Име": "Георги Димитров", "Клас": "8Б"},
        {"Име": "Елена Стоянова", "Клас": "8Б"},
        {"Име": "Никола Василев", "Клас": "8А"}
    ]

if "grades" not in st.session_state:
    st.session_state.grades = [
        {"Ученик": "Иван Петров", "Предмет": "Математика", "Оценка": 5},
        {"Ученик": "Иван Петров", "Предмет": "Информатика", "Оценка": 6},
        {"Ученик": "Мария Георгиева", "Предмет": "Математика", "Оценка": 6},
        {"Ученик": "Мария Георгиева", "Предмет": "БЕЛ", "Оценка": 6},
        {"Ученик": "Георги Димитров", "Предмет": "История", "Оценка": 4},
        {"Ученик": "Елена Стоянова", "Предмет": "Английски език", "Оценка": 5},
        {"Ученик": "Никола Василев", "Предмет": "Математика", "Оценка": 3}
    ]

# Заглавие с иконка
st.title("🎓 Учителски AI Асистент & Дневник Pro")
st.markdown("Интелигентно пространство за управление на учебния процес, оценки и изготвяне на уроци.")

# --- ВИЗУУАЛНИ МЕТРИКИ (Статистика) ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="👥 Общо ученици", value=len(st.session_state.students))
with col2:
    st.metric(label="📚 Активни уроци", value=len(st.session_state.lessons))
with col3:
    st.metric(label="📝 Записани оценки", value=len(st.session_state.grades))
with col4:
    if st.session_state.grades:
        avg_all = sum([g["Оценка"] for g in st.session_state.grades]) / len(st.session_state.grades)
        st.metric(label="⭐ Среден успех", value=f"{avg_all:.2f}")
    else:
        st.metric(label="⭐ Среден успех", value="Няма")

st.divider()

# --- СТРАНИЧНО МЕНЮ ЗА УПРАВЛЕНИЕ ---
with st.sidebar:
    st.header("⚙️ Учителски панел")
    menu_choice = st.selectbox("Избери действие:", ["📖 Уроци", "👨‍🎓 Ученици", "📝 Оценки"])
    
    st.markdown("---")

    if menu_choice == "📖 Уроци":
        st.subheader("➕ Нов урок")
        lesson_subject = st.text_input("Предмет:", placeholder="напр. Физика")
        lesson_topic = st.text_input("Тема:", placeholder="напр. Законите на Нютон")
        if st.button("Добави урок", type="primary", use_container_width=True):
            if lesson_subject and lesson_topic:
                st.session_state.lessons.append({"Предмет": lesson_subject, "Тема": lesson_topic})
                st.success("Успешно добавен урок!")
                st.rerun()
            else:
                st.warning("Моля, попълни всички полета.")

    elif menu_choice == "👨‍🎓 Ученици":
        st.subheader("➕ Нов ученик")
        student_name = st.text_input("Име и фамилия:", placeholder="напр. Александър Иванов")
        student_class = st.text_input("Клас:", placeholder="напр. 9Б")
        if st.button("Добави ученик", type="primary", use_container_width=True):
            if student_name and student_class:
                st.session_state.students.append({"Име": student_name, "Клас": student_class})
                st.success("Ученикът е добавен!")
                st.rerun()
            else:
                st.warning("Моля, попълни име и клас.")

    elif menu_choice == "📝 Оценки":
        st.subheader("➕ Нова оценка")
        if not st.session_state.students:
            st.info("Първо добави ученици.")
        else:
            student_names = [s["Име"] for s in st.session_state.students]
            selected_student = st.selectbox("Избери ученик:", student_names)
            grade_subject = st.text_input("Предмет:", placeholder="напр. Математика")
            grade_value = st.selectbox("Оценка:", [2, 3, 4, 5, 6], index=4)
            if st.button("Запиши оценка", type="primary", use_container_width=True):
                if grade_subject:
                    st.session_state.grades.append({
                        "Ученик": selected_student,
                        "Предмет": grade_subject,
                        "Оценка": grade_value
                    })
                    st.success("Оценката е записана!")
                    st.rerun()
                else:
                    st.warning("Въведи предмет.")

    st.markdown("---")
    if st.button("🗑️ Изчисти всички данни", type="secondary", use_container_width=True):
        st.session_state.lessons = []
        st.session_state.students = []
        st.session_state.grades = []
        st.rerun()

# --- ПОКАЗВАНЕ НА ТАБЛИЦИТЕ С ДАННИ В ИНТЕРФЕЙСА ---
tab_view1, tab_view2, tab_view3 = st.tabs(["📖 Уроци", "👨‍🎓 Ученици", "📝 Дневник с оценки"])

with tab_view1:
    st.subheader("Списък с учебни материали и теми")
    if st.session_state.lessons:
        st.dataframe(st.session_state.lessons, use_container_width=True)
    else:
        st.info("Все още няма добавени уроци.")

with tab_view2:
    st.subheader("Регистър на учениците")
    if st.session_state.students:
        st.dataframe(st.session_state.students, use_container_width=True)
    else:
        st.info("Все още няма добавени ученици.")

with tab_view3:
    st.subheader("Всички поставени оценки")
    if st.session_state.grades:
        st.dataframe(st.session_state.grades, use_container_width=True)
    else:
        st.info("Все още няма записани оценки.")

st.divider()

# --- ОСНОВЕН ЧАТБОТ МОДУЛ ---
st.subheader("💬 AI Учителски асистент (Чат)")
st.markdown("Задавай въпроси от типа: *'Кой има най-много оценки?'*, *'Напиши ми план за урок по Математика'* или *'Какъв е средният успех на Иван Петров?'*")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Показване на историята на чата
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Поле за въвеждане на съобщение
if prompt := st.chat_input("Напиши своя въпрос към AI асистента..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Създаване на контекст от актуалните данни
    teacher_context = (
        f"Ти си интелигентен училищен асистент на български език. "
        f"Ето актуалните данни от дневника на учителя:\n"
        f"- Уроци: {st.session_state.lessons}\n"
        f"- Ученици: {st.session_state.students}\n"
        f"- Оценки: {st.session_state.grades}\n"
        f"Използвай тези данни точно, за да даваш отговори, анализи и предложения."
    )

    model_messages = [{"role": "system", "content": teacher_context}] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("AI асистентът анализира данните..."):
            output = chatbot(model_messages, max_new_tokens=300)
            bot_response = output[0]["generated_text"][-1]["content"]
            st.markdown(bot_response)
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
