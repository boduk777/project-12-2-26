import streamlit as st
import pandas as pd
import plotly.express as px

# Настройка на страницата
st.set_page_config(
    page_title="QUANTUM // EduCore OS v3", 
    page_icon="⚡", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- КИБЕР-ТЕХНОЛОГИЧЕН CSS ДИЗАЙН ---
st.markdown("""
<style>
    .stApp {
        background-color: #090d16;
        color: #e2e8f0;
        font-family: 'Inter', -apple-system, sans-serif;
    }
    
    [data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
    }
    
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        color: #f8fafc;
        letter-spacing: -0.5px;
    }
    
    h1 {
        background: linear-gradient(90deg, #38bdf8 0%, #818cf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
    }

    div.stForm, .tech-card, div[data-testid="stExpander"] {
        background: rgba(15, 23, 42, 0.7) !important;
        backdrop-filter: blur(12px);
        border-radius: 14px;
        padding: 20px;
        border: 1px solid rgba(56, 189, 248, 0.15);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: all 0.3s ease;
    }
    
    div[data-testid="stExpander"]:hover {
        border-color: rgba(56, 189, 248, 0.4);
        box-shadow: 0 10px 30px -10px rgba(56, 189, 248, 0.3);
    }
    
    .stButton>button {
        border-radius: 10px;
        font-weight: 600;
        background: linear-gradient(135deg, #0284c7 0%, #4f46e5 100%);
        color: #ffffff;
        border: 1px solid rgba(56, 189, 248, 0.3);
        padding: 0.6rem 1.2rem;
        box-shadow: 0 4px 20px rgba(2, 132, 199, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #0ea5e9 0%, #6366f1 100%);
        box-shadow: 0 6px 25px rgba(14, 165, 233, 0.6);
        border-color: rgba(56, 189, 248, 0.8);
        transform: translateY(-2px);
    }
    
    .tech-metric {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(15, 23, 42, 0.9) 100%);
        border: 1px solid rgba(56, 189, 248, 0.2);
        padding: 20px;
        border-radius: 14px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# --- ИНИЦИАЛИЗИРАНЕ НА СЕСИЯТА ---
if "lessons" not in st.session_state:
    st.session_state.lessons = [
        {"title": "Квантови изчисления и алгоритми", "content": "Въведение в кубити, суперпозиция и квантово преплитане."},
        {"title": "Невронни мрежи и Deep Learning", "content": "Архитектура на изкуствените невронни мрежи и трениране на модели."}
    ]
if "students" not in st.session_state:
    st.session_state.students = {
        "Александър Николов": 5.80, 
        "Виктория Георгиева": 6.00,
        "Калоян Петров": 5.25,
        "Стела Василева": 5.90
    }
if "attendance" not in st.session_state:
    st.session_state.attendance = {student: "Присъства" for student in st.session_state.students.keys()}
if "homeworks" not in st.session_state:
    st.session_state.homeworks = [
        {"task": "Проект по изкуствен интелект", "deadline": "2026-03-15", "status": "Активно"}
    ]
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "⚡ **EduCore OS v3.0** инициализиран. Учителският контролен панел е активен."}
    ]

# --- СТАНИЧНО МЕНЮ ---
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #38bdf8; margin-bottom: 0;'>⚡ EduCore OS</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 11px; color: #64748b; letter-spacing: 1px;'>TEACHER COMMAND SUITE</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    tab = st.radio(
        "Учителски модули", 
        ["📂 Учебни материали", "📊 Оценки и Анализ", "📋 Присъствие", "📝 Домашни задачи", "🤖 Невро-Асистент"]
    )
    
    st.markdown("---")
    st.markdown("""
        <div style='background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.3); padding: 10px; border-radius: 8px; text-align: center;'>
            <p style='font-size: 11px; color: #34d399; margin: 0;'>● СИСТЕМА: ОПЕРАТИВНА</p>
            <p style='font-size: 9px; color: #64748b; margin: 2px 0 0 0;'>Режим: Пълен учителски достъп</p>
        </div>
    """, unsafe_allow_html=True)

# ==========================================
# СЕКЦИЯ 1: УРОЦИ И МАТЕРИАЛИ
# ==========================================
if tab == "📂 Учебни материали":
    st.title("📂 Управление на учебни модули")
    st.markdown("Създавайте и публикувайте образователни материали за класа.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("### ➕ Нов учебен модул")
        with st.form("lesson_form", clear_on_submit=True):
            lesson_title = st.text_input("Заглавие на модула", placeholder="напр. Киберсигурност в мрежата")
            lesson_content = st.text_area("Съдържание / Описание", placeholder="Въведете детайли за урока...")
            submitted = st.form_submit_button("Публикувай модул")
            
            if submitted:
                if lesson_title and lesson_content:
                    st.session_state.lessons.append({"title": lesson_title, "content": lesson_content})
                    st.success(f"Модул '{lesson_title}' беше добавен успешно!")
                else:
                    st.warning("Моля, попълнете заглавието и съдържанието.")

    with col2:
        st.subheader("📚 Активни модули")
        if not st.session_state.lessons:
            st.info("Няма налични модули.")
        else:
            for i, lesson in enumerate(st.session_state.lessons):
                with st.expander(f"🔹 Модул 0{i+1}: {lesson['title']}"):
                    st.write(lesson["content"])

# ==========================================
# СЕКЦИЯ 2: ОЦЕНКИ И АНАЛИЗ (С PLOTLY ГРАФИКИ)
# ==========================================
elif tab == "📊 Оценки и Анализ":
    st.title("📊 Телеметрия и Анализ на успеваемостта")
    st.markdown("Статистика в реално време и графично разпределение на оценките.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.session_state.students:
        total_students = len(st.session_state.students)
        avg_grade = sum(st.session_state.students.values()) / total_students
        
        m1, m2 = st.columns(2)
        with m1:
            st.markdown(f"""
                <div class="tech-metric">
                    <p style="color: #94a3b8; margin:0; font-size:12px; font-family:monospace; text-transform:uppercase;">Общ брой ученици</p>
                    <h2 style="color: #38bdf8; margin:8px 0 0 0; font-weight:800;">{total_students}</h2>
                </div>
            """, unsafe_allow_html=True)
        with m2:
            st.markdown(f"""
                <div class="tech-metric">
                    <p style="color: #94a3b8; margin:0; font-size:12px; font-family:monospace; text-transform:uppercase;">Среден успех на класа</p>
                    <h2 style="color: #34d399; margin:8px 0 0 0; font-weight:800;">{avg_grade:.2f}</h2>
                </div>
            """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.subheader("⚙️ Управление на ученици и оценки")
        with st.form("grade_form"):
            student_name = st.text_input("Име на ученик", placeholder="напр. Иван Иванов")
            grade = st.number_input("Оценка", min_value=2.0, max_value=6.0, step=0.5, value=5.5)
            save_btn = st.form_submit_button("Запази оценка")
            
            if save_btn:
                if student_name.strip():
                    st.session_state.students[student_name] = grade
                    if student_name not in st.session_state.attendance:
                        st.session_state.attendance[student_name] = "Присъства"
                    st.success(f"Записано: {student_name} -> {grade}")
                    st.rerun()
                else:
                    st.warning("Моля, въведете име.")

        if st.session_state.students:
            df_export = pd.DataFrame(list(st.session_state.students.items()), columns=["Ученик", "Оценка"])
            csv = df_export.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Експорт на оценките (CSV)",
                data=csv,
                file_name='ocenki_klas.csv',
                mime='text/csv'
            )

    with col2:
        st.subheader("📈 Визуализация и Таблица")
        if st.session_state.students:
            df = pd.DataFrame(list(st.session_state.students.items()), columns=["Ученик", "Оценка"])
            
            # Интерактивна Plotly диаграма
            fig = px.bar(
                df, x="Ученик", y="Оценка", 
                color="Оценка",
                color_continuous_scale="Viridis",
                title="Успех по ученици"
            )
            fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                font_color="#e2e8f0"
            )
            st.plotly_chart(fig, use_container_width=True)
            
            st.dataframe(df.sort_values(by="Оценка", ascending=False).reset_index(drop=True), use_container_width=True, hide_index=True)
        else:
            st.info("Няма налични данни за анализ.")

# ==========================================
# СЕКЦИЯ 3: ПРИСЪСТВИЕ (НОВА УЧИТЕЛСКА ФУНКЦИЯ)
# ==========================================
elif tab == "📋 Присъствие":
    st.title("📋 Дневен регистър на присъствието")
    st.markdown("Отбележете присъстващите и отсъстващите ученици за днешния ден.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if not st.session_state.students:
        st.info("Няма въведени ученици в системата. Добавете ги в секция 'Оценки и Анализ'.")
    else:
        with st.form("attendance_form"):
            updated_attendance = {}
            for student in st.session_state.students.keys():
                current_status = st.session_state.attendance.get(student, "Присъства")
                status = st.selectbox(
                    f"Статус за: {student}", 
                    ["Присъства", "Отсъства по уважителни причини", "Отсъства по неуважителни причини", "Закъснял"],
                    index=["Присъства", "Отсъства по уважителни причини", "Отсъства по неуважителни причини", "Закъснял"].index(current_status) if current_status in ["Присъства", "Отсъства по уважителни причини", "Отсъства по неуважителни причини", "Закъснял"] else 0
                )
                updated_attendance[student] = status
            
            save_att = st.form_submit_button("Запази присъствието")
            if save_att:
                st.session_state.attendance = updated_attendance
                st.success("Присъствието беше успешно актуализирано!")

# ==========================================
# СЕКЦИЯ 4: ДОМАШНИ ЗАДАЧИ (НОВА УЧИТЕЛСКА ФУНКЦИЯ)
# ==========================================
elif tab == "📝 Домашни задачи":
    st.title("📝 Мениджър на домашни и задания")
    st.markdown("Задавайте нови задачи и домашни работи за учениците.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.subheader("➕ Ново домашно задание")
        with st.form("hw_form", clear_on_submit=True):
            hw_task = st.text_input("Описание на задачата", placeholder="напр. Решаване на задачи 1 до 5 от стр. 42")
            hw_date = st.date_input("Краен срок")
            hw_btn = st.form_submit_button("Възложи задача")
            
            if hw_btn:
                if hw_task.strip():
                    st.session_state.homeworks.append({
                        "task": hw_task, 
                        "deadline": str(hw_date), 
                        "status": "Активно"
                    })
                    st.success("Заданието беше възложено успешно!")
                else:
                    st.warning("Моля, въведете описание.")

    with col2:
        st.subheader("📋 Активни задания")
        if not st.session_state.homeworks:
            st.info("Няма възложени домашни.")
        else:
            for idx, hw in enumerate(st.session_state.homeworks):
                with st.expander(f"📌 Задание #{idx+1} (Краен срок: {hw['deadline']})"):
                    st.write(hw["task"])
                    if st.button(f"Затвори задание #{idx+1}", key=f"close_hw_{idx}"):
                        st.session_state.homeworks.pop(idx)
                        st.rerun()

# ==========================================
# СЕКЦИЯ 5: ЧАТ АСИСТЕНТ
# ==========================================
elif tab == "🤖 Невро-Асистент":
    st.title("🤖 Невро-Асистент за учителя")
    st.markdown("Интелигентен помощник за справки относно класа, присъствието и материалите.")
    st.markdown("<br>", unsafe_allow_html=True)

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Задайте въпрос (напр. 'Кой е със среден успех над 5.50?')"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        prompt_lower = prompt.lower()
        reply = f"Запитване: *'{prompt}'* е обработено успешно."
        
        if "успех" in prompt_lower or "оценк" in prompt_lower:
            count_st = len(st.session_state.students)
            avg = sum(st.session_state.students.values()) / count_st if count_st > 0 else 0
            reply = f"📊 В класа има **{count_st} ученика**, а средният успех е **{avg:.2f}**."
        elif "присъствие" in prompt_lower or "отсъств" in prompt_lower:
            absent_count = sum(1 for status in st.session_state.attendance.values() if "Отсъства" in status)
            reply = f"📋 Към момента има **{absent_count}** отсъстващи ученици в дневника."
        elif "домашни" in prompt_lower:
            active_hw = len(st.session_state.homeworks)
            reply = f"📝 Активните домашни задания в момента са **{active_hw}**."

        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
