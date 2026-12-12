import streamlit as st
import random

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# --- СОВРЕМЕННЫЙ CSS (БЕЗ ОШИБОК) ---
st.markdown("""
<style>
    /* Подключаем шрифт */
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800&display=swap');
    
    /* Применяем шрифт ко всему приложению */
    html, body, [class*="css"] {
        font-family: 'Montserrat', sans-serif !important;
    }
    
    /* Основной фон */
    .stApp {
        background: linear-gradient(135deg, #0b0f19 0%, #1a1f2e 100%);
        color: #e0e0e0;
    }
    
    /* Заголовки */
    h1, h2, h3 {
        font-weight: 800;
        letter-spacing: -0.5px;
        color: #ffffff !important;
    }
    
    /* Стили для карточек (Glassmorphism) */
    div[data-testid="stVerticalBlock"] > div > div > div > div {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 20px;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }
    
    /* Ховер для карточек */
    div[data-testid="stVerticalBlock"] > div > div > div > div:hover {
        border-color: rgba(255, 255, 255, 0.15);
        transform: translateY(-2px);
    }
    
    /* Красивые кнопки */
    .stButton > button {
        background: linear-gradient(135deg, #e63946 0%, #c1121f 100%);
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        font-weight: 600;
        letter-spacing: 0.5px;
        transition: all 0.3s ease;
        width: 100%;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(230, 57, 70, 0.4);
    }
    
    /* Красивые чекбоксы */
    .stCheckbox > label {
        background: rgba(255, 255, 255, 0.02);
        padding: 10px 15px;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: 0.3s;
    }
    .stCheckbox > label:hover {
        border-color: #ffb703;
        background: rgba(255, 255, 255, 0.05);
    }
    
    /* Стили для слайдеров */
    .stSlider > div > div > div > div {
        background: #e63946 !important;
    }
    
    /* Боковая панель */
    section[data-testid="stSidebar"] {
        background-color: rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
</style>
""", unsafe_allow_html=True)

# --- ИНИЦИАЛИЗАЦИЯ СОСТОЯНИЯ ---
if 'ew_round' not in st.session_state: st.session_state.ew_round = 1
if 'ew_phase' not in st.session_state: st.session_state.ew_phase = 1
if 'r_health' not in st.session_state: st.session_state.r_health = 10
if 'r_morale' not in st.session_state: st.session_state.r_morale = 5
if 'menu_choice' not in st.session_state: st.session_state.menu_choice = "Главная"

# --- БОКОВОЕ МЕНЮ ---
st.sidebar.markdown("<h2 style='text-align: center; color: #e63946;'>🎲 Компаньон</h2>", unsafe_allow_html=True)
menu = st.sidebar.radio("Выберите игру:", ["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"], index=["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"].index(st.session_state.menu_choice))

# --- ГЛАВНАЯ ---
if menu == "Главная":
    st.title("🎲 Игровой Компаньон")
    st.markdown("<p style='color: #aaa; font-size: 18px;'>Твой цифровой помощник для настольных игр. Выбирай игру и начинай партию.</p>", unsafe_allow_html=True)
    st.write("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🏔️ Вечная зима")
        st.write("Трекер ресурсов и фаз для игры в палеоиндейцев.")
        if st.button("Открыть", key="btn_ew"):
            st.session_state.menu_choice = "Вечная зима"
            st.rerun()
            
    with col2:
        st.markdown("### 🏝️ Робинзон Крузо")
        st.write("Пошаговый гид по выживанию на необитаемом острове.")
        if st.button("Открыть", key="btn_r"):
            st.session_state.menu_choice = "Робинзон Крузо"
            st.rerun()
            
    with col3:
        st.markdown("### 🎲 Тейбл Тайм")
        st.write("Мини-игры для вечеринки с выбором реквизита.")
        if st.button("Открыть", key="btn_t"):
            st.session_state.menu_choice = "Тейбл Тайм"
            st.rerun()

# --- ВЕЧНАЯ ЗИМА ---
elif menu == "Вечная зима":
    st.title("🏔️ Вечная зима")
    st.markdown(f"<h4 style='color: #8ecae6;'>Раунд: {st.session_state.ew_round} | Фаза: {st.session_state.ew_phase}/4</h4>", unsafe_allow_html=True)
    st.progress(st.session_state.ew_phase / 4)
    
    if st.button("Следующая фаза ➡️"):
        if st.session_state.ew_phase < 4:
            st.session_state.ew_phase += 1
        else:
            st.session_state.ew_phase = 1
            st.session_state.ew_round += 1
        st.rerun()
        
    st.write("---")
    st.markdown("### 👥 Игроки")
    num_players = st.number_input("Сколько игроков?", 1, 4, 2)
    cols = st.columns(num_players)
    
    for i, col in enumerate(cols):
        with col:
            st.markdown(f"**Игрок {i+1}**")
            st.selectbox(f"Племя", ["Тундра", "Леса", "Степь", "Побережье"], key=f"ew_tribe_{i}")
            st.number_input("🍖 Еда", 0, 50, 5, key=f"ew_food_{i}")
            st.number_input("🛠️ Орудия", 0, 50, 3, key=f"ew_tools_{i}")

# --- РОБИНЗОН КРУЗО ---
elif menu == "Робинзон Крузо":
    st.title("🏝️ Робинзон Крузо")
    
    if 'r_round' not in st.session_state: st.session_state.r_round = 1
    if 'r_phase' not in st.session_state: st.session_state.r_phase = 1
        
    scenario = st.selectbox("Сценарий:", ["Потерпевшие кораблекрушение", "Проклятый остров", "Вулкан"])
    st.divider()
    
    st.markdown(f"<h4 style='color: #d4a373;'>Раунд: {st.session_state.r_round} | Фаза: {st.session_state.r_phase}/6</h4>", unsafe_allow_html=True)
    st.progress(st.session_state.r_phase / 6)
    
    if st.button("Следующая фаза ➡️"):
        if st.session_state.r_phase < 6:
            st.session_state.r_phase += 1
        else:
            st.session_state.r_phase = 1
            st.session_state.r_round += 1
        st.rerun()
        
    st.write("---")
    st.markdown("### ❤️ Состояние лагеря")
    col1, col2 = st.columns(2)
    with col1: st.session_state.r_health = st.slider("Здоровье", 0, 20, st.session_state.r_health)
    with col2: st.session_state.r_morale = st.slider("Мораль", 0, 10, st.session_state.r_morale)

# --- ТЕЙБЛ ТАЙМ ---
elif menu == "Тейбл Тайм":
    st.title("🎲 Тейбл Тайм")
    st.write("Выберите сезон и отметьте, что у вас есть.")
    st.divider()
    
    season = st.radio("Сезон:", ["Сезон 1: Классика", "Сезон 2: Вечеринка", "Сезон 3: Хардкор"], horizontal=True)
    st.write("---")
    
    st.markdown("### 🎒 Инвентарь")
    col1, col2, col3, col4 = st.columns(4)
    with col1: has_cards = st.checkbox("🃏 Карты")
    with col2: has_dice = st.checkbox("🎲 Кубики")
    with col3: has_paper = st.checkbox("✏️ Бумага")
    with col4: has_timer = st.checkbox("⏱️ Таймер")
    
    st.divider()
    
    GAMES_DB = {
        "Сезон 1: Классика": {
            "Яцзы (Покер на костях)": {"req": ["dice", "paper"], "rules": "Бросайте 5 кубиков до 3 раз. Записывайте комбинации. Побеждает тот, у кого больше очков."},
            "Бонжур, мадам!": {"req": ["cards"], "rules": "Реагируйте на карты: Король - честь, Туз - хлопок, Дама - 'Бонжур', Валет - 'Пардон'."},
            "Сундучки": {"req": ["cards"], "rules": "Собирайте 4 карты одного достоинства, спрашивая их у других игроков."}
        },
        "Сезон 2: Вечеринка": {
            "Импродор": {"req": ["timer"], "rules": "Ведущий задает сцену. Игроки импровизируют."},
            "Крокодил": {"req": ["paper", "timer"], "rules": "Один игрок рисует слово, остальные угадывают."}
        },
        "Сезон 3: Хардкор": {
            "Мафия": {"req": ["cards"], "rules": "Раздайте роли. Ночью мафия убивает, днем все голосуют."}
        }
    }
    
    current_games = GAMES_DB.get(season, {})
    available = []
    
    for name, data in current_games.items():
        can_play = True
        if "cards" in data["req"] and not has_cards: can_play = False
        if "dice" in data["req"] and not has_dice: can_play = False
        if "paper" in data["req"] and not has_paper: can_play = False
        if "timer" in data["req"] and not has_timer: can_play = False
        if can_play: available.append(name)
        
    if not available:
        st.warning("Нет доступных игр. Добавьте реквизит!")
    else:
        for game in available:
            with st.container():
                st.markdown(f"#### {game}")
                st.info(current_games[game]["rules"])
                if "Яцзы" in game:
                    if st.button("🎲 Бросить кубики", key=f"btn_{game}"):
                        dice = [random.randint(1, 6) for _ in range(5)]
                        st.markdown(f"<h1 style='text-align: center; color: #ffb703;'>{' '.join(str(d) for d in dice)}</h1>", unsafe_allow_html=True)
