import streamlit as st
import random

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# --- CSS (ОСТАВЛЯЕМ СТИЛЬ МОСИГРЫ) ---
st.markdown("""
<style>
    header {visibility: hidden;}
    .block-container { padding-top: 2rem; max-width: 1200px; }
    .stApp { background-color: #0b0e14; color: #e0e0e0; font-family: sans-serif; }
    h1, h2, h3 { color: #ffffff !important; font-weight: 700; }
    .stButton > button { background-color: #7b2cbf; color: white; border-radius: 8px; border: none; padding: 8px 16px; font-weight: 600; }
    .stButton > button:hover { background-color: #9d4edd; }
    section[data-testid="stSidebar"] { background-color: #121620; border-right: 1px solid #1f2533; }
    
    .game-card {
        background: #151a24; border: 1px solid #222a38; border-radius: 12px;
        padding: 15px; text-align: center; height: 220px; 
        display: flex; flex-direction: column; justify-content: space-between;
    }
    .game-card:hover { border-color: #7b2cbf; transform: translateY(-3px); }
    .game-card h4 { margin: 0; font-size: 16px; color: #fff; }
    .game-card p { margin: 0; font-size: 12px; color: #888; }
    .game-icon { font-size: 40px; margin-bottom: 10px; }
</style>
""", unsafe_allow_html=True)

# --- ИНИЦИАЛИЗАЦИЯ ---
if 'menu_choice' not in st.session_state: st.session_state.menu_choice = "Главная"
if 'selected_game' not in st.session_state: st.session_state.selected_game = None

# --- БОКОВОЕ МЕНЮ ---
st.sidebar.title("🎲 Компаньон")
menu = st.sidebar.radio("Навигация:", ["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"], index=["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"].index(st.session_state.menu_choice))

if menu != "Тейбл Тайм":
    st.session_state.selected_game = None

# --- ГЛАВНАЯ ---
if menu == "Главная":
    st.title("Игровой Компаньон")
    st.write("Выберите раздел в меню слева.")

# --- ВЕЧНАЯ ЗИМА ---
elif menu == "Вечная зима":
    st.title("🏔️ Вечная зима: Палеоиндейцы")
    st.write("Трекер ресурсов и фаз (в разработке).")

# --- РОБИНЗОН КРУЗО ---
elif menu == "Робинзон Крузо":
    st.title("🏝️ Робинзон Крузо")
    st.write("Гид по выживанию (в разработке).")

# --- ТЕЙБЛ ТАЙМ (СПИСОК ИГР) ---
elif menu == "Тейбл Тайм":
    # ТОЛЬКО ТЕ ИГРЫ, КОТОРЫЕ ТЫ ДАВАЛ
    GAMES_DB = {
        "Бонжур, мадам!": {"icon": "🃏", "req": "Карты", "type": "Реакция", "rules": "Реагируйте на карты: Король - честь, Туз - хлопок, Дама - 'Бонжур', Валет - 'Пардон'. Кто ошибся - забирает карты."},
        "Сундучки": {"icon": "🧰", "req": "Карты", "type": "Сеты", "rules": "Собирайте 4 карты одного достоинства, спрашивая их у других."},
        "Яцзы": {"icon": "🎲", "req": "Кубики", "type": "Кости", "rules": "Бросайте 5 кубиков до 3 раз. Записывайте комбинации."},
        "Крокодил": {"icon": "🐊", "req": "Бумага", "type": "Рисование", "rules": "Один игрок рисует слово, остальные угадывают. Нельзя писать буквы."},
        "Мафия": {"icon": "🕵️", "req": "Карты", "type": "Социальная", "rules": "Раздайте роли. Ночью мафия убивает, днем все голосуют."},
        "Импродор": {"icon": "🎭", "req": "Таймер", "type": "Импровизация", "rules": "Ведущий задает сцену. Игроки импровизируют."},
        "Пароль": {"icon": "🗣️", "req": "Карты", "type": "Ассоциации", "rules": "Один игрок объясняет слово, не называя однокоренных."}
    }

    if st.session_state.selected_game is None:
        st.title("🎲 Тейбл Тайм")
        
        # Фильтры
        game_types = ["Все"] + list(set(g["type"] for g in GAMES_DB.values()))
        selected_type = st.selectbox("Фильтр по жанру:", game_types)
        
        filtered_games = {k: v for k, v in GAMES_DB.items() if selected_type == "Все" or v["type"] == selected_type}
        
        # Сетка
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

    else:
        # Экран правил
        game = st.session_state.selected_game
        data = GAMES_DB[game]
        
        if st.button("← Назад"):
            st.session_state.selected_game = None
            st.rerun()
            
        st.title(f"{data['icon']} {game}")
        st.markdown(f"**Тип:** {data['type']} | **Реквизит:** {data['req']}")
        st.divider()
        st.info(data["rules"])
        
        if game == "Яцзы":
            if st.button("🎲 Бросить кубики"):
                dice = [random.randint(1, 6) for _ in range(5)]
                st.markdown(f"<h1 style='text-align: center; color: #7b2cbf;'>{' '.join(str(d) for d in dice)}</h1>", unsafe_allow_html=True)
