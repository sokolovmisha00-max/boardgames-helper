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
    st.write("Выберите игру, чтобы прочитать правила.")
    
    st.divider()

    # Список игр
    games = [
        "Бонжур, мадам!",
        "Сундучки",
        "Яцзы",
        "Крокодил",
        "Мафия",
        "Импродор",
        "Пароль",
        "Контакт",
        "Бум"
    ]

    selected_game = st.selectbox("Выберите игру из сборника:", games)

    st.divider()

    # Вывод правил
    if selected_game == "Бонжур, мадам!":
        st.markdown("### 🃏 Бонжур, мадам!")
        st.write("""
        **Что нужно:** Колода карт.
        
        **Как играть:**
        1. Раздайте карты поровну. Игроки по очереди выкладывают одну карту в центр.
        2. Реагируйте на карты:
           *   **Король** — отдать честь.
           *   **Туз** — хлопнуть по столу.
           *   **Дама** — крикнуть «Бонжур, мадам!».
           *   **Валет** — крикнуть «Пардон, месье!».
        3. Кто ошибся или замешкался — забирает все карты из центра.
        4. Побеждает тот, кто первым избавится от всех карт.
        """)
    elif selected_game == "Сундучки":
        st.markdown("### 🧰 Сундучки")
        st.write("""
        **Что нужно:** Колода карт.
        
        **Как играть:**
        1. Раздайте по 4 карты. Игроки по очереди спрашивают у соперника карту определенного достоинства.
        2. Если у соперника есть такая карта — он отдает её. Если нет — вы берете карту из колоды.
        3. Соберите 4 карты одного достоинства — это «сундучок» (уберите его).
        4. Побеждает тот, кто соберет больше сундучков.
        """)
    elif selected_game == "Яцзы":
        st.markdown("### 🎲 Яцзы")
        st.write("""
        **Что нужно:** 5 кубиков, бумага и карандаш.
        
        **Как играть:**
        1. Каждый игрок бросает 5 кубиков (до 3 раз за ход, оставляя нужные).
        2. Результат записывается в таблицу (сумма единиц, двоек... каре, фулл-хаус, стрит).
        3. Побеждает тот, кто наберет больше всех очков после заполнения таблицы.
        """)
        if st.button("🎲 Бросить кубики"):
            import random
            dice = [random.randint(1, 6) for _ in range(5)]
            st.markdown(f"<h1 style='text-align: center; color: #e63946;'>{' '.join(str(d) for d in dice)}</h1>", unsafe_allow_html=True)
    elif selected_game == "Крокодил":
        st.markdown("### 🐊 Крокодил")
        st.write("""
        **Что нужно:** Бумага, карандаш, таймер.
        
        **Как играть:**
        1. Один игрок вытягивает слово и рисует его на бумаге.
        2. Остальные пытаются угадать слово.
        3. Нельзя писать буквы, цифры или произносить звуки.
        """)
    elif selected_game == "Мафия":
        st.markdown("### 🕵️ Мафия")
        st.write("""
        **Что нужно:** Колода карт (или бумажки с ролями).
        
        **Как играть:**
        1. Ведущий раздает роли: Мирные, Мафия, Комиссар.
        2. Ночью мафия «убивает» игрока, Комиссар проверяет.
        3. Днем все обсуждают и голосуют, кого казнить.
        4. Побеждает команда, которая уничтожит противников.
        """)
    else:
        st.markdown(f"### {selected_game}")
        st.info("Правила этой игры пока в разработке. Я могу добавить их, если ты подскажешь точную механику!")
