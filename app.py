import streamlit as st
import random

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# --- ИНИЦИАЛИЗАЦИЯ СОСТОЯНИЯ ---
if 'ew_round' not in st.session_state: st.session_state.ew_round = 1
if 'r_health' not in st.session_state: st.session_state.r_health = 10
if 'r_morale' not in st.session_state: st.session_state.r_morale = 5

# --- БОКОВОЕ МЕНЮ ---
st.sidebar.title("🎲 Компаньон")
menu = st.sidebar.radio("Выберите игру:", ["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"])

# --- ДИНАМИЧЕСКИЙ СТИЛЬ (МЕНЯЕТСЯ ОТ ИГРЫ) ---
# Настройки для каждой игры: (Цвет акцента, Фоновое изображение/градиент)
THEMES = {
    "Главная": {"color": "#e63946", "bg": "linear-gradient(135deg, #0e1117 0%, #1a1c23 100%)"},
    "Вечная зима": {"color": "#8ecae6", "bg": "linear-gradient(135deg, #0e1117 0%, #1d3557 100%)"}, # Ледяной синий
    "Робинзон Крузо": {"color": "#d4a373", "bg": "linear-gradient(135deg, #0e1117 0%, #2d1e12 100%)"}, # Песочный/коричневый
    "Тейбл Тайм": {"color": "#ffb703", "bg": "linear-gradient(135deg, #0e1117 0%, #2b2d42 100%)"} # Золотой/игровой
}

current_theme = THEMES.get(menu, THEMES["Главная"])

st.markdown(f"""
<style>
    header {{visibility: hidden;}}
    .block-container {{padding-top: 2rem;}}
    
    /* Динамический фон */
    .stApp {{ background: {current_theme['bg']} !important; color: #fafafa; }}
    
    /* Динамический цвет заголовков */
    h1, h2, h3 {{ color: {current_theme['color']} !important; font-family: 'Inter', sans-serif; }}
    
    /* Кнопки */
    .stButton>button {{
        background-color: {current_theme['color']};
        color: #0e1117; /* Темный текст на яркой кнопке */
        border-radius: 8px; border: none; padding: 10px 24px; font-weight: bold; transition: 0.3s; width: 100%;
    }}
    .stButton>button:hover {{ opacity: 0.8; color: #0e1117; }}
    
    /* Поля и слайдеры */
    .stNumberInput input {{ background-color: #1e2129; color: white; border: 1px solid {current_theme['color']}; border-radius: 6px; }}
    .stSlider {{ color: {current_theme['color']}; }}
    
    section[data-testid="stSidebar"] {{ background-color: rgba(0,0,0,0.4); backdrop-filter: blur(10px); }}
</style>
""", unsafe_allow_html=True)

# --- ГЛАВНАЯ ---
if menu == "Главная":
    st.title("Добро пожаловать в Игровой Компаньон!")
    st.write("Твой цифровой помощник для настольных игр. Выбирай игру слева и начинай партию.")
    st.info("💡 Совет: держи это приложение открытым на телефоне или планшете во время игры.")

# --- ВЕЧНАЯ ЗИМА ---
elif menu == "Вечная зима":
    st.title("🏔️ Вечная зима: Палеоиндейцы")
    
    col_r, col_btn = st.columns([3, 1])
    with col_r: st.markdown(f"### Текущий раунд: **{st.session_state.ew_round}**")
    with col_btn:
        if st.button("Следующий раунд ➡️"):
            st.session_state.ew_round += 1
            st.rerun()
            
    st.divider()
    st.markdown("### 📦 Ваши ресурсы")
    col1, col2, col3 = st.columns(3)
    with col1: st.number_input("🍖 Еда", 0, 50, 5, key="ew_food")
    with col2: st.number_input("🛠️ Орудия", 0, 50, 3, key="ew_tools")
    with col3: st.number_input("✋ Очки труда", 0, 50, 10, key="ew_labor")
    
    st.divider()
    st.markdown("### 📜 Фазы раунда")
    st.write("""
    1. **Размещение рабочих:** Отправьте соплеменников на гексы.
    2. **Добыча:** Соберите еду и орудия.
    3. **Затмение:** Подсчитайте влияние на треках.
    """)

# --- РОБИНЗОН КРУЗО ---
elif menu == "Робинзон Крузо":
    st.title("🏝️ Робинзон Крузо")
    
    st.markdown("### ❤️ Состояние лагеря")
    col1, col2 = st.columns(2)
    with col1: st.session_state.r_health = st.slider("Здоровье (Жизни)", 0, 20, st.session_state.r_health)
    with col2: st.session_state.r_morale = st.slider("Моральный дух", 0, 10, st.session_state.r_morale)
        
    st.divider()
    st.markdown("### ✅ Чек-лист фаз раунда")
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.checkbox("1. События", key="r_ev")
        st.checkbox("2. Моральный дух", key="r_mo")
        st.checkbox("3. Добыча", key="r_ga")
    with col_p2:
        st.checkbox("4. Действия", key="r_ac")
        st.checkbox("5. Погода", key="r_we")
        st.checkbox("6. Ночь", key="r_ni")
        
    if st.button("🔄 Сбросить фазы"):
        for k in ["r_ev", "r_mo", "r_ga", "r_ac", "r_we", "r_ni"]: st.session_state[k] = False
        st.rerun()

# --- ТЕЙБЛ ТАЙМ (С РАЗДЕЛЕНИЕМ ПО СЕЗОНАМ) ---
elif menu == "Тейбл Тайм":
    st.title("🎲 Тейбл Тайм")
    
    # Выбор сезона
    season = st.selectbox("Выберите сезон:", ["Сезон 1 (Классика)", "Сезон 2 (Продвинутый)", "Сезон 3 (Хардкор)"])
    st.divider()

    if "Сезон 1" in season:
        game = st.selectbox("Игра из 1-го сезона:", ["Импродор", "Яцзы", "Пароль"])
        if game == "Импродор":
            st.info("Импровизация. Придумайте историю с тремя словами.")
            if st.button("Слова"):
                st.success(", ".join(random.sample(["Космос", "Пират", "Дракон", "Шпион", "Магия", "Зомби"], 3)))
        elif game == "Яцзы":
            st.info("Покер на костях.")
            if st.button("Бросить 5 кубиков"):
                st.markdown(f"<h2 style='color:{current_theme['color']};'>{' '.join(str(random.randint(1,6)) for _ in range(5))}</h2>", unsafe_allow_html=True)
        elif game == "Пароль":
            st.info("Объясните слово, не называя его.")
            if st.button("Слово"):
                st.info(f"Секретное слово: **{random.choice(['Солнце', 'Собака', 'Компьютер', 'Пицца'])}**")

    elif "Сезон 2" in season:
        st.info("Сезон 2 в разработке (добавим игры, когда ты скажешь).")
        
    elif "Сезон 3" in season:
        st.info("Сезон 3 в разработке (добавим игры, когда ты скажешь).")
