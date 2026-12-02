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

# Инициализиране на списъка с предмети (можеш да ги променяш и добавяш)
if "subjects" not in st.session_state:
    st.session_state.subjects = [
        "Математика", "БЕЛ", "История", "Информатика", 
        "Английски език", "Физика", "Химия", "Биология"
    ]

if "lessons" not in st.session_state:
    st.session_state.lessons = [
        {"Предмет": "Математика", "Тема": "Квадратни уравнения"},
        {"Предмет": "БЕЛ", "Тема": "Сложни изречения"}
    ]

if "students" not in st.session_state:
    st.session_state.students = [
        {"Име": "Иван Петров", "Клас": "8А"},
        {"Име": "Мария Георгиева", "Клас": "8А"},
        {"Име": "Георги Димитров", "Клас": "8Б"}
    ]

if "grades" not in st.session_state:
    st.session_state.grades = [
        {"Ученик": "Иван Петров", "Предмет": "Математика", "Оценка": 5},
        {"Ученик": "Мария Георгиева", "Клас": "Математика", "Оценка": 6},
        {"Ученик": "Георги Димитров", "Клас": "История", "Оценка": 4}
    ]

# Заглавие
st.title("🎓 Учителски AI Асистент & Персонализиран Дневник")
st.markdown("Управлявай предмети, ученици, оценки и следи справката за представянето на всеки ученик.")

# --- ВИЗУУАЛНИ МЕТРИКИ ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="👥 Общо ученици", value=len(st.session_state.students))
with col2:
    st.metric(label="📖 Предмети", value=len(st.session_state.subjects))
with col3:
    st.metric(label="📝 Записани оценки", value=len(st.session_state.grades))
with col4:
    if st.session_state.grades:
        avg_all = sum([g["Оценка"] for g in st.session_state.grades]) / len(st.session_state.grades)
        st.metric(label="⭐ Общ среден успех", value=f"{avg_all:.2f}")
    else:
        st.metric(label="⭐ Общ среден успех", value="Няма")

st.divider()

# --- СТРАНИЧНО МЕНЮ ЗА УПРАВЛЕНИЕ ---
with st.sidebar:
    st.header("⚙️ Учителски панел")
    menu_choice = st.selectbox(
        "Избери действие:", 
        ["📚 Предмети", "👨‍🎓 Ученици", "📝 Оценки", "📖 Уроци"]
    )
    
    st.markdown("---")

    # 1. Управление на предмети (добавяне на нови)
    if menu_choice == "📚 Предмети":
        st.subheader("➕ Добави предмет")
        new_subject = st.text_input("Име на предмета:", placeholder="напр. Музика или География")
        if st.button("Добави предмет", type="primary", use_container_width=True):
            if new_subject and new_subject not in st.session_state.subjects:
                st.session_state.subjects.append(new_subject)
                st.success(f"Предметът '{new_subject}' е добавен!")
                st.rerun()
            elif new_subject in st.session_state.subjects:
                st.warning("Този предмет вече съществува.")
            else:
                st.warning("Въведи име на предмета.")

        st.markdown("### Налични предмети:")
        for subj in st.session_state.subjects:
            st.write(f"• {subj}")

    # 2. Управление на ученици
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

    # 3. Управление на оценки (използва динамичните предмети)
    elif menu_choice == "📝 Оценки":
        st.subheader("➕ Нова оценка")
        if not st.session_state.students:
            st.info("Първо добави ученици.")
        else:
            student_names = [s["Име"] for s in st.session_state.students]
            selected_student = st.selectbox("Избери ученик:", student_names)
            
            # Избор от твоите собствени предмети
            selected_subject = st.selectbox("Избери предмет:", st.session_state.subjects)
            grade_value = st.selectbox("Оценка:", [2, 3, 4, 5, 6], index=4)
            
            if st.button("Запиши оценка", type="primary", use_container_width=True):
                st.session_state.grades.append({
                    "Ученик": selected_student,
                    "Предмет": selected_subject,
                    "Оценка": grade_value
                })
                st.success("Оценката е записана!")
                st.rerun()

    # 4. Управление на уроци
    elif menu_choice == "📖 Уроци":
        st.subheader("➕ Нов урок")
        lesson_subject = st.selectbox("Предмет за урока:", st.session_state.subjects)
        lesson_topic = st.text_input("Тема на урока:", placeholder="напр. Въведение")
        if st.button("Добави урок", type="primary", use_container_width=True):
            if lesson_topic:
                st.session_state.lessons.append({"Предмет": lesson_subject, "Тема": lesson_topic})
                st.success("Урокът е добавен!")
                st.rerun()
            else:
                st.warning("Въведи тема.")

    st.markdown("---")
    if st.button("🗑️ Изчисти всички данни", type="secondary", use_container_width=True):
        st.session_state.subjects = ["Математика", "БЕЛ", "История", "Информатика", "Английски език"]
        st.session_state.lessons = []
        st.session_state.students = []
        st.session_state.grades = []
        st.rerun()

# --- ОСНОВНИ ТАБОВЕ ЗА ПРЕГЛЕД И СПРАВКИ ---
tab_view1, tab_view2, tab_view3, tab_view4 = st.tabs([
    "📊 Справка за справянето на учениците", 
    "👨‍🎓 Ученици", 
    "📝 Всички оценки", 
    "📖 Уроци"
])

# Таб 1: Как са се справили учениците (индивидуална справка)
with tab_view1:
    st.subheader("📈 Индивидуална справка за представяне на ученик")
    if not st.session_state.students:
        st.info("Няма добавени ученици.")
    else:
        student_names = [s["Име"] for s in st.session_state.students]
        chosen_student = st.selectbox("Избери ученик за справка:", student_names, key="report_student")
        
        # Намираме класа на ученика
        student_info = next((s for s in st.session_state.students if s["Име"] == chosen_student), None)
        if student_info:
            st.write(f"**Клас:** {student_info['Клас']}")
            
        # Филтрираме оценките за този ученик
        student_grades = [g for g in st.session_state.grades if g["Ученик"] == chosen_student]
        
        if student_grades:
            st.write("**Оценки по предмети:**")
            st.dataframe(student_grades, use_container_width=True)
            
            # Изчисляване на среден успех за конкретния ученик
            avg_student = sum([g["Оценка"] for g in student_grades]) / len(student_grades)
            st.success(f"🌟 Среден успех на {chosen_student}: **{avg_student:.2f}**")
        else:
            st.info(f"Ученикът {chosen_student} все още няма записани оценки.")

with tab_view2:
    st.subheader("Регистър на учениците")
    if st.session_state.students:
        st.dataframe(st.session_state.students, use_container_width=True)
    else:
        st.info("Все още няма добавени ученици.")

with tab_view3:
    st.subheader("Пълен дневник с оценки")
    if st.session_state.grades:
        st.dataframe(st.session_state.grades, use_container_width=True)
    else:
        st.info("Все още няма записани оценки.")

with tab_view4:
    st.subheader("Списък с учебни материали")
    if st.session_state.lessons:
        st.dataframe(st.session_state.lessons, use_container_width=True)
    else:
        st.info("Все още няма добавени уроци.")

st.divider()

# --- ОСНОВЕН ЧАТБОТ МОДУЛ ---
st.subheader("💬 AI Учителски асистент (Чат)")
st.markdown("Питай бота например: *'Кой ученик има най-висок успех?'*, *'Как се е справил Иван Петров?'* или *'Напиши ми план за урок по [предмет]'*")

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

    # Контекст за модела
    teacher_context = (
        f"Ти си интелигентен училищен асистент на български език. "
        f"Ето актуалните данни от дневника:\n"
        f"- Предмети: {st.session_state.subjects}\n"
        f"- Уроци: {st.session_state.lessons}\n"
        f"- Ученици: {st.session_state.students}\n"
        f"- Оценки: {st.session_state.grades}\n"
        f"Използвай тези данни точно, за да даваш отговори как са се справили учениците и да помагаш с планове за уроци."
    )

    model_messages = [{"role": "system", "content": teacher_context}] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("AI асистентът анализира данните..."):
            output = chatbot(model_messages, max_new_tokens=300)
            bot_response = output[0]["generated_text"][-1]["content"]
            st.markdown(bot_response)
            st.session_state.messages.append({"role": "assistant", "content": bot_response}))
