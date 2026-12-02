import streamlit as st
import pandas as pd

# Настройка на страницата (задължително първа Streamlit команда)
st.set_page_config(
    page_title="EduSpace | Учителски и ученически портал", 
    page_icon="🎓", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- МОДЕРЕН CSS ДИЗАЙН ---
st.markdown("""
<style>
    /* Основни цветове и фон */
    .stApp {
        background-color: #f8fafc;
        color: #1e293b;
    }
    
    /* Стил за страничната лента */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }
    
    /* Персонализирани заглавия */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        color: #0f172a;
    }
    
    /* Картовиден контейнер за уроци и секции */
    .css-1r6slb0, div.stForm {
        background: #ffffff;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
        border: 1px solid #e2e8f0;
    }
    
    /* Бутони */
    .stButton>button {
        border-radius: 8px;
        font-weight: 600;
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        box-shadow: 0 6px 15px rgba(37, 99, 235, 0.3);
        transform: translateY(-1px);
    }
    
    /* Метрики и статистики */
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
    }
</style>
""", unsafe_allow_html=True)

# --- ИНИЦИАЛИЗИРАНЕ НА ДАННИТЕ ---
if "lessons" not in st.session_state:
    st.session_state.lessons = [
        {"title": "Введение в програмирането с Python", "content": "Запознаване с основните типове данни, променливи и синтаксис."},
        {"title": "Основи на базите данни", "content": "Как да съхраняваме и извличаме информация структурирано."}
    ]
if "students" not in st.session_state:
    st.session_state.students = {
        "Иван Иванов": 5.50, 
        "Мария Петрова": 6.00,
        "Георги Георгиев": 4.75,
        "Елена Димитрова": 5.25
    }
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Здравейте! Аз съм Вашият интелигентен училищен асистент. Как мога да Ви помогна днес?"}
    ]

# --- СТАНИЧНО МЕНЮ (SIDEBAR) ---
with st.sidebar:
    st.image("https://img.icons8.com/color/96/graduation-cap.png", width=70)
    st.markdown("### **EduSpace Portal**")
    st.markdown("Модерна среда за ученици и учители.")
    st.markdown("---")
    
    tab = st.radio(
        "Навигация", 
        ["📖 Уроци и Материали", "🎓 Ученици и Оценки", "💬 Интелигентен Чат"]
    )
    
    st.markdown("---")
    st.markdown("<p style='font-size: 12px; color: #64748b;'>Системен статус: <span style='color: #10b981;'>●</span> Активна</p>", unsafe_allow_html=True)

# ==========================================
# СЕКЦИЯ 1: УРОЦИ И МАТЕРИАЛИ
# ==========================================
if tab == "📖 Уроци и Материали":
    st.title("📖 Управление на уроци")
    st.markdown("Създавайте, организирайте и преглеждайте учебни материали лесно и бързо.")
    
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("### ➕ Добавяне на нов урок")
        with st.form("lesson_form", clear_on_submit=True):
            lesson_title = st.text_input("Заглавие на урока", placeholder="напр. Квантова физика - въведение")
            lesson_content = st.text_area("Съдържание / Описание", placeholder="Въведете детайли или бележки към урока тук...")
            submitted = st.form_submit_button("Публикувай урок")
            
            if submitted:
                if lesson_title and lesson_content:
                    st.session_state.lessons.append({"title": lesson_title, "content": lesson_content})
                    st.success(f"Урокът '{lesson_title}' беше добавен успешно!")
                else:
                    st.warning("Моля, попълнете заглавието и съдържанието на урока.")

    with col2:
        st.subheader("📚 Налични уроци")
        if not st.session_state.lessons:
            st.info("Все още няма добавени уроци в системата.")
        else:
            for i, lesson in enumerate(st.session_state.lessons):
                with st.expander(f"📌 Урок {i+1}: {lesson['title']}"):
                    st.write(lesson["content"])
                    st.markdown(f"<span style='font-size: 11px; color: #94a3b8;'>Индекс: #{i+1}</span>", unsafe_allow_html=True)

# ==========================================
# СЕКЦИЯ 2: УЧЕНИЦИ И ОЦЕНКИ
# ==========================================
elif tab == "🎓 Ученици и Оценки":
    st.title("🎓 Ученици и Оценки")
    st.markdown("Управление на успеваемостта и справки за класа.")
    
    # Статистически карти в горната част
    if st.session_state.students:
        total_students = len(st.session_state.students)
        avg_grade = sum(st.session_state.students.values()) / total_students
        
        m1, m2 = st.columns(2)
        with m1:
            st.markdown(f"""
                <div class="metric-card">
                    <h4 style="color: #64748b; margin:0; font-size:14px;">Общ брой ученици</h4>
                    <h2 style="color: #2563eb; margin:5px 0 0 0;">{total_students}</h2>
                </div>
            """, unsafe_allow_html=True)
        with m2:
            st.markdown(f"""
                <div class="metric-card">
                    <h4 style="color: #64748b; margin:0; font-size:14px;">Среден успех на класа</h4>
                    <h2 style="color: #10b981; margin:5px 0 0 0;">{avg_grade:.2f}</h2>
                </div>
            """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.subheader("📝 Въвеждане / Редакция")
        with st.form("grade_form"):
            student_name = st.text_input("Име и фамилия на ученик", placeholder="напр. Петър Петров")
            grade = st.number_input("Оценка", min_value=2.0, max_value=6.0, step=0.5, value=5.5)
            save_btn = st.form_submit_button("Запази оценка")
            
            if save_btn:
                if student_name.strip():
                    st.session_state.students[student_name] = grade
                    st.success(f"Успешно записване: {student_name} -> {grade}")
                else:
                    st.warning("Моля, въведете валидно име на ученик.")

    with col2:
        st.subheader("📊 Таблица с оценките")
        if st.session_state.students:
            df = pd.DataFrame(list(st.session_state.students.items()), columns=["Ученик", "Оценка"])
            # Сортиране по оценка низходящо по подразбиране
            df = df.sort_values(by="Оценка", ascending=False).reset_index(drop=True)
            st.dataframe(df, use_container_width=True, hide_index=True)
            
            # Бутон за изчистване/нулиране при нужда
            if st.button("🗑️ Изчисти всички записи"):
                st.session_state.students = {}
                st.rerun()
        else:
            st.info("Няма въведени ученици в списъка.")

# ==========================================
# СЕКЦИЯ 3: ЧАТ АСИСТЕНТ
# ==========================================
elif tab == "💬 Интелигентен Чат":
    st.title("💬 Училищен чат асистент")
    st.markdown("Задавайте въпроси относно уроците, статуса на класа или системата.")

    # Показване на историята на съобщенията
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Поле за чат вход
    if prompt := st.chat_input("Напишете въпрос тук... (напр. 'Колко урока има?')"):
        # Добавяне на потребителското съобщение
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Интелигентен отговор на база ключови думи
        prompt_lower = prompt.lower()
        reply = f"Благодаря за въпроса! Получих съобщението: *'{prompt}'*. Системата работи отлично."
        
        if "уроци" in prompt_lower or "урок" in prompt_lower:
            count = len(st.session_state.lessons)
            reply = f"📖 Към момента в платформата има качени **{count} урока**. Можете да ги разгледате в секция 'Уроци и Материали'."
        elif "ученик" in prompt_lower or "оценк" in prompt_lower:
            count_st = len(st.session_state.students)
            avg = sum(st.session_state.students.values()) / count_st if count_st > 0 else 0
            reply = f"🎓 В системата са регистрирани **{count_st} ученици**, а средният успех на класа е **{avg:.2f}**."
        elif "здравей" in prompt_lower or "привет" in prompt_lower:
            reply = "Здравейте! Готов съм да ви съдействам с учебния процес днес. Какво бихте искали да направим?"

        # Добавяне на отговора на асистента
        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
