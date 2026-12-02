import streamlit as st
import pandas as pd

st.set_page_config(page_title="Учителски и ученически портал", layout="wide")

st.title("📚 Учителски и ученически портал")

# Инициализиране на данните за сесията
if "lessons" not in st.session_state:
    st.session_state.lessons = []
if "students" not in st.session_state:
    st.session_state.students = {"Иван Иванов": 5.50, "Мария Петрова": 6.00}
if "messages" not in st.session_state:
    st.session_state.messages = []

# Странично меню
tab = st.sidebar.radio(
    "Навигация", 
    ["Уроци", "Ученици и Оценки", "Чат асистент"]
)

# --- СЕКЦИЯ 1: УРОЦИ ---
if tab == "Уроци":
    st.header("📖 Управление на уроци")
    
    with st.form("lesson_form"):
        lesson_title = st.text_input("Заглавие на урока")
        lesson_content = st.text_area("Съдържание / Описание")
        submitted = st.form_submit_button("Добави урок")
        
        if submitted and lesson_title:
            st.session_state.lessons.append({"title": lesson_title, "content": lesson_content})
            st.success(f"Урокът '{lesson_title}' беше добавен успешно!")

    st.subheader("Списък с уроци")
    if not st.session_state.lessons:
        st.info("Все още няма добавени уроци.")
    else:
        for i, lesson in enumerate(st.session_state.lessons):
            with st.expander(f"Урок {i+1}: {lesson['title']}"):
                st.write(lesson["content"])

# --- СЕКЦИЯ 2: УЧЕНИЦИ И ОЦЕНКИ ---
elif tab == "Ученици и Оценки":
    st.header("🎓 Ученици и Оценки")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Добавяне / Редактиране на оценка")
        student_name = st.text_input("Име на ученик")
        grade = st.number_input("Оценка", min_value=2.0, max_value=6.0, step=0.5, value=5.0)
        
        if st.button("Запази оценка"):
            if student_name:
                st.session_state.students[student_name] = grade
                st.success(f"Запазена оценка за {student_name}: {grade}")
            else:
                st.warning("Моля, въведете име на ученик.")

    with col2:
        st.subheader("Справка с оценки")
        if st.session_state.students:
            df = pd.DataFrame(list(st.session_state.students.items()), columns=["Ученик", "Оценка"])
            st.dataframe(df, use_container_width=True)
        else:
            st.info("Няма въведени ученици.")

# --- СЕКЦИЯ 3: ЧАТ АСИСТЕНТ (Без API ключ) ---
elif tab == "Чат асистент":
    st.header("💬 Училищен чат")
    st.write("Тук можете да задавате въпроси или да водите дискусия.")

    # Показване на историята на чата
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Поле за въвеждане на съобщение
    if prompt := st.chat_input("Напишете съобщение тук..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Автоматичен отговор без външни API ключове
        reply = f"Получих вашето съобщение: '{prompt}'. Системата работи нормално!"
        
        # Може да добавим елементарна логика, ако питат за уроци
        if "уроци" in prompt.lower():
            reply = f"Към момента имате добавени {len(st.session_state.lessons)} урока в системата."

        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
