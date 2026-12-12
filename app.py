import streamlit as st

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# --- СОВРЕМЕННЫЙ CSS (В СТИЛЕ MOSIGRA) ---
st.markdown("""
<style>
    /* Убираем белые полосы, делаем темный фон */
    header {visibility: hidden;}
    .block-container { padding-top: 2rem; padding-bottom: 2rem; max-width: 1200px; }
    
    .stApp {
        background-color: #0b0e14; /* Темно-синий/черный */
        color: #e0e0e0;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }
    
    /* Красивые заголовки */
    h1, h2, h3 { color: #ffffff !important; font-weight: 700; letter-spacing: -0.5px; }
    
    /* Кнопки */
    .stButton > button {
        background-color: #7b2cbf; /* Фиолетовый, как на референсе */
        color: white;
        border-radius: 8px;
        border: none;
        padding: 8px 16px;
        font-weight: 600;
        transition: 0.2s;
    }
    .stButton > button:hover { background-color: #9d4edd; color: white; }
    
    /* Боковая панель */
    section[data-testid="stSidebar"] {
        background-color: #121620;
        border-right: 1px solid #1f2533;
    }
    
    /* Карточки игр */
    .game-card {
        background: #151a24;
        border: 1px solid #222a38;
        border-radius: 12px;
        padding: 15px;
        text-align: center;
        transition: 0.3s;
        height: 220px; /* Фиксированная высота */
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .game-card:hover {
        border-color: #7b2cbf;
        transform: translateY(-3px);
        box-shadow: 0 4px 15px rgba(123, 44, 191, 0.2);
    }
    .game-card h4 { margin: 0; font-size: 16px; color: #fff; }
    .game-card p { margin: 0; font-size: 12px; color: #888; }
    .game-icon { font-size: 40px; margin-bottom: 10px; }
</style>
""", unsafe_allow_html=True)

# --- ДАННЫЕ (БАЗА ИГР) ---
GAMES_DB = {
    "Бонжур, мадам!": {
        "icon": "🃏", "req": "Карты", "type": "Реакция",
        "rules": "Реагируйте на карты: Король - честь, Туз - хлопок, Дама - 'Бонжур', Валет - 'Пардон'. Кто ошибся - забирает карты."
    },
    "Сундучки": {
        "icon": "🧰", "req": "Карты", "type": "Сеты",
        "rules": "Собирайте 4 карты одного достоинства, спрашивая их у других игроков. Побеждает тот, кто соберет больше сундучков."
    },
    "Яцзы": {
        "icon": "🎲", "req": "Кубики", "type": "Кости",
        "rules": "Бросайте 5 кубиков до 3 раз. Записывайте комбинации в таблицу. Побеждает тот, у кого больше очков."
    },
    "Крокодил": {
        "icon": "🐊", "req": "Бумага", "type": "Рисование",
        "rules": "Один игрок рисует слово, остальные угадывают. Нельзя писать буквы и цифры."
    },
    "Мафия": {
        "icon": "🕵️", "req": "Карты", "type": "Социальная",
        "rules": "Раздайте роли (Мирные, Мафия, Комиссар). Ночью мафия убивает, днем все голосуют."
    },
    "Импродор": {
        "icon": "🎭", "req": "Таймер", "type": "Импровизация",
        "rules": "Ведущий задает сцену. Игроки импровизируют. Используйте кубик для проверки успеха действий."
    },
    "Пароль": {
        "icon": "🗣️", "req": "Карты", "type": "Ассоциации",
        "rules": "Один игрок видит слово и объясняет его, не называя однокоренных. Остальные угадывают."
    },
    "Контакт": {
        "icon": "🔗", "req": "Слова", "type": "Ассоциации",
        "rules": "Ведущий загадывает слово. Игроки пытаются его угадать, подсказывая ассоциации."
    },
    "Бум": {
        "icon": "💣", "req": "Таймер", "type": "Скорость",
        "rules": "Игроки называют слова на заданную тему на скорость. Кто замешкался - проиграл."
    }
}

# --- ИНИЦИАЛИЗАЦИЯ ---
if 'selected_game' not in st.session_state:
    st.session_state.selected_game = None

# --- БОКОВОЕ МЕНЮ (ФИЛЬТРЫ) ---
st.sidebar.title("🎲 Игровой Компаньон")
st.sidebar.write("Выберите игру, чтобы узнать правила.")
st.sidebar.divider()

# Фильтр по типу
game_types = ["Все"] + list(set(g["type"] for g in GAMES_DB.values()))
selected_type = st.sidebar.selectbox("Жанр:", game_types)

# --- ГЛАВНЫЙ ЭКРАН ---
if st.session_state.selected_game is None:
    st.title("🎲 Библиотека игр")
    st.write("Выберите игру из списка ниже.")
    
    # Фильтрация
    filtered_games = {k: v for k, v in GAMES_DB.items() if selected_type == "Все" or v["type"] == selected_type}
    
    # Вывод в виде сетки (3 колонки)
    cols = st.columns(3)
    for i, (name, data) in enumerate(filtered_games.items()):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="game-card">
                <div class="game-icon">{data['icon']}</div>
                <h4>{name}</h4>
                <p>{data['type']} • {data['req']}</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Подробнее", key=f"btn_{name}"):
                st.session_state.selected_game = name
                st.rerun()

# --- ЭКРАН ПРАВИЛ ---
else:
    game = st.session_state.selected_game
    data = GAMES_DB[game]
    
    if st.button("← Назад к списку"):
        st.session_state.selected_game = None
        st.rerun()
        
    st.title(f"{data['icon']} {game}")
    st.markdown(f"**Тип:** {data['type']} | **Реквизит:** {data['req']}")
    st.divider()
    
    st.markdown("### 📜 Правила")
    st.info(data["rules"])
    
    # Для Яцзы добавим генератор
    if game == "Яцзы":
        if st.button("🎲 Бросить кубики"):
            import random
            dice = [random.randint(1, 6) for _ in range(5)]
            st.markdown(f"<h1 style='text-align: center; color: #7b2cbf;'>{' '.join(str(d) for d in dice)}</h1>", unsafe_allow_html=True)
