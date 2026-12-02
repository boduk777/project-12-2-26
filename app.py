import streamlit as st
import pandas as pd

st.set_page_config(page_title="Teacher & Student Portal", layout="wide")

st.title("📚 Teacher & Student Portal")

# Initialize Session State for data persistence during the session
if "lessons" not in st.session_state:
    st.session_state.lessons = []
if "students" not in st.session_state:
    st.session_state.students = {"Иван Иванов": 5.50, "Мария Петрова": 6.00}
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar Navigation
tab = st.sidebar.radio("Навигация", ["Уроци (Lessons)", "Ученици и Оценки (Students & Grades)", "Чат (Chat)"])

# --- TAB 1: LESSONS ---
if tab == "Уроци (Lessons)":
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

# --- TAB 2: STUDENTS & GRADES ---
elif tab == "Ученици и Оценки (Students & Grades)":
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

# --- TAB 3: CHAT ---
elif tab == "Чат (Chat)":
    st.header("💬 Ученически и учителски чат")
    st.write("Задавайте въпроси или обсъждайте уроци в реално време тук.")

    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Accept user input
    if prompt := st.chat_input("Напишете съобщение..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Simple automated response simulation (or echo)
        response = f"Системата регистрира съобщението: '{prompt}'"
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)
