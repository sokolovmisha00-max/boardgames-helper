import streamlit as st
import random

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# --- СОВРЕМЕННЫЙ CSS (БЕЗ ЛИШНИХ БЛОКОВ) ---
st.markdown("""
<style>
    /* Убираем белые полосы сверху и делаем отступы */
    header {visibility: hidden;}
    .block-container { padding-top: 2rem; padding-bottom: 2rem; max-width: 1100px; }
    
    /* Фон приложения */
    .stApp {
        background: #0f1115;
        color: #e0e0e0;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }
    
    /* Заголовки */
    h1, h2, h3 { color: #ffffff !important; font-weight: 600; }
    
    /* Делаем кнопки аккуратными */
    .stButton > button {
        background-color: #e63946;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 8px 16px;
        font-weight: 500;
        transition: all 0.2s;
    }
    .stButton > button:hover { background-color: #d62839; color: white; }
    
    /* Стили для радио-кнопок (Сезоны) - делаем их таблетками */
    div[role="radiogroup"] {
        display: flex;
        gap: 10px;
        margin-bottom: 20px;
    }
    div[role="radiogroup"] label {
        background-color: #1c1f26;
        border: 1px solid #333;
        padding: 8px 16px;
        border-radius: 20px;
        cursor: pointer;
        transition: 0.2s;
    }
    div[role="radiogroup"] label:hover {
        border-color: #e63946;
    }
    
    /* Карточки игр */
    .game-card {
        background: #1c1f26;
        border: 1px solid #2a2e38;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 15px;
    }
    .game-card h4 { margin-top: 0; color: #e63946; }
    
    /* Боковая панель */
    section[data-testid="stSidebar"] {
        background-color: #121419;
        border-right: 1px solid #2a2e38;
    }
</style>
""", unsafe_allow_html=True)

# --- ИНИЦИАЛИЗАЦИЯ ---
if 'menu_choice' not in st.session_state: st.session_state.menu_choice = "Главная"

# --- БОКОВОЕ МЕНЮ ---
st.sidebar.title("🎲 Компаньон")
menu = st.sidebar.radio("Выберите игру:", ["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"], index=["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"].index(st.session_state.menu_choice))

# --- ГЛАВНАЯ ---
if menu == "Главная":
    st.title("Игровой Компаньон")
    st.write("Добро пожаловать. Выберите игру в меню слева или нажмите на карточку ниже.")
    st.write("---")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 🏔️ Вечная зима")
        st.write("Трекер ресурсов и фаз.")
        if st.button("Открыть", key="btn_ew"): st.session_state.menu_choice = "Вечная зима"; st.rerun()
    with col2:
        st.markdown("### 🏝️ Робинзон Крузо")
        st.write("Гид по выживанию.")
        if st.button("Открыть", key="btn_r"): st.session_state.menu_choice = "Робинзон Крузо"; st.rerun()
    with col3:
        st.markdown("### 🎲 Тейбл Тайм")
        st.write("Мини-игры на вечер.")
        if st.button("Открыть", key="btn_t"): st.session_state.menu_choice = "Тейбл Тайм"; st.rerun()

# --- ТЕЙБЛ ТАЙМ ---
elif menu == "Тейбл Тайм":
    st.title("🎲 Тейбл Тайм")
    
    # Сезоны
    season = st.radio("Выберите сезон:", ["Сезон 1: Классика", "Сезон 2: Вечеринка", "Сезон 3: Хардкор"], horizontal=True)
    
    st.write("### 🎒 Что у вас есть?")
    # Инвентарь в одну строку
    col1, col2, col3, col4 = st.columns(4)
    with col1: has_cards = st.checkbox("🃏 Карты")
    with col2: has_dice = st.checkbox("🎲 Кубики")
    with col3: has_paper = st.checkbox("✏️ Бумага")
    with col4: has_timer = st.checkbox("⏱️ Таймер")
    
    st.write("---")
    
    GAMES_DB = {
        "Сезон 1: Классика": {
            "Яцзы (Покер на костях)": {"req": ["dice", "paper"], "rules": "Бросайте 5 кубиков до 3 раз. Записывайте комбинации в таблицу. Побеждает тот, у кого больше очков после заполнения таблицы."},
            "Бонжур, мадам!": {"req": ["cards"], "rules": "Реагируйте на карты: Король - честь, Туз - хлопок, Дама - 'Бонжур', Валет - 'Пардон'. Кто ошибся - забирает карты из центра."},
            "Сундучки": {"req": ["cards"], "rules": "Собирайте 4 карты одного достоинства. Спрашивайте карты у других игроков. Побеждает тот, кто соберет больше сундучков."}
        },
        "Сезон 2: Вечеринка": {
            "Импродор (Импровизация)": {"req": ["timer"], "rules": "Ведущий задает сцену. Игроки импровизируют. Используйте кубик для проверки успеха действий."},
            "Крокодил": {"req": ["paper", "timer"], "rules": "Один игрок рисует слово, остальные угадывают. Нельзя писать буквы и цифры."}
        },
        "Сезон 3: Хардкор": {
            "Мафия": {"req": ["cards"], "rules": "Раздайте роли (Мирные, Мафия, Комиссар). Ночью мафия убивает, днем все голосуют."}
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
        st.info("Нет доступных игр. Отметьте нужный реквизит выше.")
    else:
        for game in available:
            # Выводим игры в красивых карточках
            st.markdown(f"""
            <div class="game-card">
                <h4>{game}</h4>
                <p style="color: #aaa; font-size: 14px;">{current_games[game]['rules']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            if "Яцзы" in game:
                if st.button("🎲 Бросить кубики", key=f"btn_{game}"):
                    dice = [random.randint(1, 6) for _ in range(5)]
                    st.markdown(f"<h1 style='text-align: center; color: #e63946;'>{' '.join(str(d) for d in dice)}</h1>", unsafe_allow_html=True)
