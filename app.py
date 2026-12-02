import streamlit as st
import pandas as pd

# Настройка на страницата
st.set_page_config(
    page_title="QUANTUM // EduCore OS", 
    page_icon="⚡", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- КУБЪР-ТЕХНОЛОГИЧЕН CSS ДИЗАЙН ---
st.markdown("""
<style>
    /* Основен фон и шрифтове */
    .stApp {
        background-color: #090d16;
        color: #e2e8f0;
        font-family: 'Inter', -apple-system, sans-serif;
    }
    
    /* Футуристичен Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
    }
    
    /* Стилизиране на заглавията с лек светещ ефект */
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

    /* Стъклени панели (Glassmorphism containers) */
    div.stForm, .tech-card, div[data-testid="stExpander"] {
        background: rgba(15, 23, 42, 0.7) !important;
        backdrop-filter: blur(12px);
        border-radius: 14px;
        padding: 20px;
        border: 1px solid rgba(56, 189, 248, 0.15);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    div[data-testid="stExpander"]:hover {
        border-color: rgba(56, 189, 248, 0.4);
        box-shadow: 0 10px 30px -10px rgba(56, 189, 248, 0.3);
    }
    
    /* Неонови технологични бутони */
    .stButton>button {
        border-radius: 10px;
        font-weight: 600;
        background: linear-gradient(135deg, #0284c7 0%, #4f46e5 100%);
        color: #ffffff;
        border: 1px solid rgba(56, 189, 248, 0.3);
        padding: 0.6rem 1.2rem;
        box-shadow: 0 4px 20px rgba(2, 132, 199, 0.4);
        transition: all 0.3s ease;
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #0ea5e9 0%, #6366f1 100%);
        box-shadow: 0 6px 25px rgba(14, 165, 233, 0.6);
        border-color: rgba(56, 189, 248, 0.8);
        transform: translateY(-2px);
    }
    
    /* Инфо метрики в стил киберпространство */
    .tech-metric {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(15, 23, 42, 0.9) 100%);
        border: 1px solid rgba(56, 189, 248, 0.2);
        padding: 22px;
        border-radius: 14px;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
    }
    
    /* Таблици */
    dataframe, [data-testid="stDataFrame"] {
        border-radius: 10px;
        overflow: hidden;
        border: 1px solid #1e293b;
    }
</style>
""", unsafe_allow_html=True)

# --- ДАННИ НА СЕСИЯТА ---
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
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "⚡ **EduCore v2.5** инициализиран. Системата работи в оптимален режим. С какво мога да ви съдействам?"}
    ]

# --- СТАНИЧНО МЕНЮ (SIDEBAR) ---
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #38bdf8; margin-bottom: 0;'>⚡ EduCore OS</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 11px; color: #64748b; letter-spacing: 1px;'>QUANTUM EDUCATIONAL SUITE</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    tab = st.radio(
        "Навигационен модул", 
        ["📂 Учебни модули", "📊 Телеметрия (Оценки)", "🤖 Невро-Асистент"]
    )
    
    st.markdown("---")
    st.markdown("""
        <div style='background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.3); padding: 10px; border-radius: 8px; text-align: center;'>
            <p style='font-size: 11px; color: #34d399; margin: 0;'>● СИСТЕМА: ОПЕРАТИВНА</p>
            <p style='font-size: 9px; color: #64748b; margin: 2px 0 0 0;'>Протокол: Secure Web-Socket</p>
        </div>
    """, unsafe_allow_html=True)

# ==========================================
# СЕКЦИЯ 1: УРОЦИ И МАТЕРИАЛИ
# ==========================================
if tab == "📂 Учебни модули":
    st.title("📂 Управление на учебни модули")
    st.markdown("Интерфейс за инжектиране и управление на образователни матрици и лекции.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("### ➕ Нов учебен модул")
        with st.form("lesson_form", clear_on_submit=True):
            lesson_title = st.text_input("Идентификатор / Заглавие", placeholder="напр. Киберсигурност v1.0")
            lesson_content = st.text_area("Дата-съдържание / Описание", placeholder="Въведете съдържанието на модула тук...")
            submitted = st.form_submit_button("Инжектирай модул")
            
            if submitted:
                if lesson_title and lesson_content:
                    st.session_state.lessons.append({"title": lesson_title, "content": lesson_content})
                    st.success(f"Модул '{lesson_title}' беше успешно синхронизиран!")
                else:
                    st.warning("Моля, попълнете заглавието и съдържанието.")

    with col2:
        st.subheader("📚 Активни модули в мрежата")
        if not st.session_state.lessons:
            st.info("Няма налични модули в базата данни.")
        else:
            for i, lesson in enumerate(st.session_state.lessons):
                with st.expander(f"🔹 Модул 0{i+1}: {lesson['title']}"):
                    st.write(lesson["content"])
                    st.markdown(f"<span style='font-size: 10px; color: #38bdf8; font-family: monospace;'>Хеш ID: #MOD-00{i+1}-SECURE</span>", unsafe_allow_html=True)

# ==========================================
# СЕКЦИЯ 2: УЧЕНИЦИ И ОЦЕНКИ (ТЕЛЕМЕТРИЯ)
# ==========================================
elif tab == "📊 Телеметрия (Оценки)":
    st.title("📊 Телеметрия и Успеваемост")
    st.markdown("Мониторинг на академичните постижения в реално време.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Визуални метрик панели
    if st.session_state.students:
        total_students = len(st.session_state.students)
        avg_grade = sum(st.session_state.students.values()) / total_students
        
        m1, m2 = st.columns(2)
        with m1:
            st.markdown(f"""
                <div class="tech-metric">
                    <p style="color: #94a3b8; margin:0; font-size:12px; font-family:monospace; text-transform:uppercase;">Активни субекти (Ученици)</p>
                    <h2 style="color: #38bdf8; margin:8px 0 0 0; font-weight:800;">{total_students}</h2>
                </div>
            """, unsafe_allow_html=True)
        with m2:
            st.markdown(f"""
                <div class="tech-metric">
                    <p style="color: #94a3b8; margin:0; font-size:12px; font-family:monospace; text-transform:uppercase;">Индекс на справяне (Среден успех)</p>
                    <h2 style="color: #34d399; margin:8px 0 0 0; font-weight:800;">{avg_grade:.2f}</h2>
                </div>
            """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.subheader("⚙️ Калибриране на оценка")
        with st.form("grade_form"):
            student_name = st.text_input("Идентификатор на ученик", placeholder="напр. Иван Иванов")
            grade = st.number_input("Оценка (Метрика)", min_value=2.0, max_value=6.0, step=0.5, value=5.5)
            save_btn = st.form_submit_button("Запази в мрежата")
            
            if save_btn:
                if student_name.strip():
                    st.session_state.students[student_name] = grade
                    st.success(f"Записано: {student_name} -> {grade}")
                else:
                    st.warning("Моля, въведете име на субекта.")

    with col2:
        st.subheader("📈 Матрица с оценки")
        if st.session_state.students:
            df = pd.DataFrame(list(st.session_state.students.items()), columns=["Субект (Ученик)", "Оценка"])
            df = df.sort_values(by="Оценка", ascending=False).reset_index(drop=True)
            st.dataframe(df, use_container_width=True, hide_index=True)
            
            if st.button("🗑️ Изчисти цялата матрица"):
                st.session_state.students = {}
                st.rerun()
        else:
            st.info("Няма данни в матрицата.")

# ==========================================
# СЕКЦИЯ 3: ЧАТ АСИСТЕНТ (НЕВРО-АССИСТЕНТ)
# ==========================================
elif tab == "🤖 Невро-Асистент":
    st.title("🤖 Невро-Асистент v2")
    st.markdown("Директен интерфейс за комуникация с вградения лингвистичен модул.")
    st.markdown("<br>", unsafe_allow_html=True)

    # Чат хронология
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Вход за съобщения
    if prompt := st.chat_input("Задайте въпрос към невро-асистента..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Логика за отговор
        prompt_lower = prompt.lower()
        reply = f"Запитване: *'{prompt}'* е обработено успешно от ядрото на системата."
        
        if "уроци" in prompt_lower or "модул" in prompt_lower:
            count = len(st.session_state.lessons)
            reply = f"⚡ Активните учебни модули в системата са точно **{count}**."
        elif "ученик" in prompt_lower or "оценк" in prompt_lower or "успех" in prompt_lower:
            count_st = len(st.session_state.students)
            avg = sum(st.session_state.students.values()) / count_st if count_st > 0 else 0
            reply = f"📊 Анализът показва **{count_st}** регистрирани субекта със среден индекс на успеваемост **{avg:.2f}**."
        elif "статус" in prompt_lower or "система" in prompt_lower:
            reply = "🟢 Всички подсистеми функционират в нормален режим. Сигурността и криптирането са активни."

        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
