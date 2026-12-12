import streamlit as st
import random

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# --- КАСТОМНЫЙ CSS ДЛЯ ЧИСТОГО ТЕМНОГО ДИЗАЙНА ---
st.markdown("""
<style>
    /* Убираем белые полосы сверху */
    header {visibility: hidden;}
    .block-container {padding-top: 2rem;}
    
    /* Основной фон */
    .stApp { background-color: #0e1117; color: #fafafa; }
    
    /* Заголовки */
    h1, h2, h3 { color: #e63946 !important; font-family: 'Inter', sans-serif; }
    
    /* Красивые кнопки */
    .stButton>button {
        background-color: #e63946;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        font-weight: bold;
        transition: 0.3s;
        width: 100%;
    }
    .stButton>button:hover { background-color: #ff4d5a; color: white; }
    
    /* Поля ввода */
    .stNumberInput input { background-color: #1e2129; color: white; border: 1px solid #444; border-radius: 6px; }
    
    /* Боковая панель */
    section[data-testid="stSidebar"] { background-color: #161a23; }
</style>
""", unsafe_allow_html=True)

# --- ИНИЦИАЛИЗАЦИЯ СОСТОЯНИЯ ---
if 'ew_round' not in st.session_state: st.session_state.ew_round = 1
if 'r_health' not in st.session_state: st.session_state.r_health = 10
if 'r_morale' not in st.session_state: st.session_state.r_morale = 5

# --- БОКОВОЕ МЕНЮ ---
st.sidebar.title("🎲 Компаньон")
menu = st.sidebar.radio("Выберите игру:", ["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"])

# --- ГЛАВНАЯ ---
if menu == "Главная":
    st.title("Добро пожаловать в Игровой Компаньон!")
    st.write("Твой цифровой помощник для настольных игр. Выбирай игру слева и начинай партию.")
    st.info("💡 Совет: держи это приложение открытым на телефоне или планшете во время игры, чтобы не отвлекаться на бумажки.")

# --- ВЕЧНАЯ ЗИМА ---
elif menu == "Вечная зима":
    st.title("🏔️ Вечная зима: Палеоиндейцы")
    
    col_r, col_btn = st.columns([3, 1])
    with col_r:
        st.markdown(f"### Текущий раунд: **{st.session_state.ew_round}**")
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
    st.markdown("### 📜 Фазы раунда (шпаргалка)")
    st.write("""
    1. **Размещение рабочих:** Отправьте соплеменников на гексы.
    2. **Добыча:** Соберите еду, орудия и очки труда.
    3. **Подготовка к затмению:** Разожгите костры и принесите подношения.
    4. **Затмение:** Подсчитайте влияние на треках.
    """)

# --- РОБИНЗОН КРУЗО ---
elif menu == "Робинзон Крузо":
    st.title("🏝️ Робинзон Крузо")
    
    st.markdown("### ❤️ Состояние лагеря")
    col1, col2 = st.columns(2)
    with col1:
        st.session_state.r_health = st.slider("Здоровье (Жизни)", 0, 20, st.session_state.r_health)
    with col2:
        st.session_state.r_morale = st.slider("Моральный дух", 0, 10, st.session_state.r_morale)
        
    st.divider()
    st.markdown("### ✅ Чек-лист фаз раунда")
    st.write("Отмечайте пройденные фазы, чтобы ничего не забыть:")
    
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.checkbox("1. События (Тянем карту)", key="r_ev")
        st.checkbox("2. Моральный дух (Проверка)", key="r_mo")
        st.checkbox("3. Добыча (Собираем ресурсы)", key="r_ga")
    with col_p2:
        st.checkbox("4. Действия (Ходим)", key="r_ac")
        st.checkbox("5. Погода (Кубик)", key="r_we")
        st.checkbox("6. Ночь (Кормим лагерь)", key="r_ni")
        
    if st.button("🔄 Сбросить фазы для нового раунда"):
        for k in ["r_ev", "r_mo", "r_ga", "r_ac", "r_we", "r_ni"]:
            st.session_state[k] = False
        st.rerun()

# --- ТЕЙБЛ ТАЙМ ---
elif menu == "Тейбл Тайм":
    st.title("🎲 Тейбл Тайм")
    st.write("Мини-игры из сборника Импровизаторов.")
    
    game = st.selectbox("Выберите игру:", ["Импродор (Импровизация)", "Яцзы (Покер на костях)", "Пароль (Ассоциации)"])
    
    st.divider()
    
    if "Импродор" in game:
        st.markdown("### 🎭 Импродор")
        st.write("Вытяните три случайных слова и придумайте с ними историю.")
        if st.button("Сгенерировать 3 слова"):
            words = ["Космос", "Пират", "Дракон", "Шпион", "Робот", "Магия", "Ковбой", "Зомби", "Любовь", "Смерть", "Телефон", "Сыр"]
            chosen = random.sample(words, 3)
            st.success(f"Ваши слова: **{chosen[0]}**, **{chosen[1]}**, **{chosen[2]}**")
            
    elif "Яцзы" in game:
        st.markdown("### 🎲 Яцзы")
        st.write("Бросьте 5 кубиков и соберите лучшую комбинацию.")
        if st.button("Бросить кости"):
            dice = [random.randint(1, 6) for _ in range(5)]
            st.markdown(f"<h1 style='text-align: center; color: #e63946;'>{' '.join(str(d) for d in dice)}</h1>", unsafe_allow_html=True)
            
    elif "Пароль" in game:
        st.markdown("### 🗣️ Пароль")
        st.write("Один игрок видит слово и объясняет его, не называя однокоренных слов.")
        if st.button("Получить секретное слово"):
            words = ["Солнце", "Собака", "Компьютер", "Дерево", "Самолет", "Океан", "Телефон", "Пицца"]
            st.info(f"Секретное слово: **{random.choice(words)}**")
