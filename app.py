import streamlit as st
import random

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# --- ИНИЦИАЛИЗАЦИЯ ВСЕХ ПЕРЕМЕННЫХ (ЗАЩИТА ОТ KEYERROR) ---
if 'r_health' not in st.session_state: st.session_state.r_health = 10
if 'r_morale' not in st.session_state: st.session_state.r_morale = 5
if 'r_round' not in st.session_state: st.session_state.r_round = 1
if 'r_phase' not in st.session_state: st.session_state.r_phase = 1

if 'ew_round' not in st.session_state: st.session_state.ew_round = 1
if 'ew_phase' not in st.session_state: st.session_state.ew_phase = 1

if 'menu_choice' not in st.session_state: st.session_state.menu_choice = "Главная"
if 'selected_game' not in st.session_state: st.session_state.selected_game = None
if 'current_filter' not in st.session_state: st.session_state.current_filter = "Все"

# --- CSS ---
st.markdown('''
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
''', unsafe_allow_html=True)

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
    st.write("Выберите раздел в меню слева или нажмите на карточку ниже.")
    st.write("---")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 🏔️ Вечная зима")
        st.write("Трекер ресурсов и фаз.")
        if st.button("Открыть", key="btn_ew"): 
            st.session_state.menu_choice = "Вечная зима"
            st.rerun()
    with col2:
        st.markdown("### 🏝️ Робинзон Крузо")
        st.write("Гид по выживанию.")
        if st.button("Открыть", key="btn_r"): 
            st.session_state.menu_choice = "Робинзон Крузо"
            st.rerun()
    with col3:
        st.markdown("### 🎲 Тейбл Тайм")
        st.write("Мини-игры на вечер.")
        if st.button("Открыть", key="btn_t"): 
            st.session_state.menu_choice = "Тейбл Тайм"
            st.rerun()

# --- ВЕЧНАЯ ЗИМА ---
elif menu == "Вечная зима":
    st.title("🏔️ Вечная зима: Палеоиндейцы")
    
    if 'ew_round' not in st.session_state: st.session_state.ew_round = 1
    if 'ew_phase' not in st.session_state: st.session_state.ew_phase = 1
    
    st.markdown(f"### 📅 Раунд: {st.session_state.ew_round} | Фаза: {st.session_state.ew_phase}/4")
    st.progress(st.session_state.ew_phase / 4)
    
    if st.button("Следующая фаза ➡️"):
        if st.session_state.ew_phase < 4:
            st.session_state.ew_phase += 1
        else:
            st.session_state.ew_phase = 1
            st.session_state.ew_round += 1
        st.rerun()

    ew_phases = {
        1: ("🌲 Размещение рабочих", "Отправьте рабочих на гексы для сбора ресурсов. Стоимость размещения зависит от трека холода."),
        2: ("🔥 Добыча и действия", "Активируйте эффекты гексов, разожгите костры, постройте здания и принесите подношения."),
        3: ("🌑 Подготовка к затмению", "Все игроки подсчитывают влияние на треках. Сбросьте рабочих."),
        4: ("✨ Затмение", "Подсчитайте очки почитания за идолов и подношения. Проверьте условия конца игры.")
    }
    st.info(f"**{ew_phases[st.session_state.ew_phase][0]}**\n\n{ew_phases[st.session_state.ew_phase][1]}")
    
    st.divider()
    st.markdown("### 👥 Игроки и ресурсы")
    
    num_players = st.number_input("Сколько игроков?", 1, 4, 2)
    cols = st.columns(num_players)
    
    for i, col in enumerate(cols):
        with col:
            st.markdown(f"**Игрок {i+1}**")
            st.selectbox("Племя", ["Тундра", "Леса", "Степь", "Побережье"], key=f"ew_tribe_{i}")
            st.number_input("🍖 Еда", 0, 50, 5, key=f"ew_food_{i}")
            st.number_input("🛠️ Орудия", 0, 50, 3, key=f"ew_tools_{i}")

# --- РОБИНЗОН КРУЗО ---
elif menu == "Робинзон Крузо":
    st.title("🏝️ Робинзон Крузо")
    
    # Инициализация
    if 'r_round' not in st.session_state: st.session_state.r_round = 1
    if 'r_phase' not in st.session_state: st.session_state.r_phase = 1
    
    st.markdown(f"### 📅 Раунд: {st.session_state.r_round} | Фаза: {st.session_state.r_phase}/6")
    st.progress(st.session_state.r_phase / 6)
    
    # Кнопка фазы
    if st.button("Выполнить фазу и перейти к следующей ➡️"):
        if st.session_state.r_phase < 6:
            st.session_state.r_phase += 1
        else:
            st.session_state.r_phase = 1
            st.session_state.r_round += 1
        st.rerun()

    # Подсказка по текущей фазе
    r_phases = {
        1: ("🃏 1. События", "Возьмите верхнюю карту Событий и примените её эффект. Проверьте особые правила сценария."),
        2: ("🌧️ 2. Погода", "Бросьте кубик погоды. Примените эффект (дождь, шторм и т.д.)."),
        3: ("🪵 3. Добыча", "Разместите фигурки на клетках добычи. Соберите дерево, еду и меха."),
        4: ("🛠️ 4. Действия", "Используйте лагерь и выполняйте действия (строительство, исследование, охота)."),
        5: ("🍖 5. Ночь", "Покормите лагерь. Если не хватит еды — потеряйте здоровье. Проверьте моральный дух."),
        6: ("☀️ 6. Новый день", "Сбросьте маркеры, передвиньте фигурки обратно в лагерь. Подготовьтесь к новому раунду.")
    }
    st.info(f"**{r_phases[st.session_state.r_phase][0]}**\n\n{r_phases[st.session_state.r_phase][1]}")
    
    st.divider()
    
    st.markdown("### ❤️ Состояние лагеря")
    col1, col2 = st.columns(2)
    with col1: 
        st.session_state.r_health = st.slider("Здоровье", 0, 20, st.session_state.r_health)
    with col2: 
        st.session_state.r_morale = st.slider("Мораль", 0, 10, st.session_state.r_morale)

# --- ТЕЙБЛ ТАЙМ ---
elif menu == "Тейбл Тайм":
    GAMES_DB = {
        "Бонжур, мадам!": {"icon": "🃏", "req": "Карты", "type": "Реакция", "rules": "Реагируйте на карты: Король - честь, Туз - хлопок, Дама - 'Бонжур', Валет - 'Пардон'. Кто ошибся - забирает карты."},
        "Сундучки": {"icon": "🧰", "req": "Карты", "type": "Сеты", "rules": "Собирайте 4 карты одного достоинства, спрашивая их у других."},
        "Яцзы": {"icon": "🎲", "req": "Кубики", "type": "Кости", "rules": "Бросайте 5 кубиков до 3 раз. Записывайте комбинации."},
        "Крокодил": {"icon": "🐊", "req": "Бумага", "type": "Рисование", "rules": "Один игрок рисует слово, остальные угадывают."},
        "Мафия": {"icon": "🕵️", "req": "Карты", "type": "Социальная", "rules": "Раздайте роли. Ночью мафия убивает, днем все голосуют."},
        "Импродор": {"icon": "🎭", "req": "Таймер", "type": "Импровизация", "rules": "Ведущий задает сцену. Игроки импровизируют."},
        "Пароль": {"icon": "🗣️", "req": "Карты", "type": "Ассоциации", "rules": "Один игрок объясняет слово, не называя однокоренных."}
    }

    if st.session_state.selected_game is None:
        st.title("🎲 Тейбл Тайм")
        # Фильтры в виде горизонтальных кнопок
        game_types = ["Все"] + list(set(g["type"] for g in GAMES_DB.values()))
        
        # Инициализация выбранного фильтра
        if 'current_filter' not in st.session_state:
            st.session_state.current_filter = "Все"
            
        # Рисуем кнопки в ряд
        cols = st.columns(len(game_types))
        for i, gtype in enumerate(game_types):
            with cols[i]:
                # Если кнопка нажата, меняем фильтр
                if st.button(gtype, key=f"filter_{gtype}", use_container_width=True):
                    st.session_state.current_filter = gtype
                    st.rerun()
        
        # Применяем фильтр
        selected_type = st.session_state.current_filter
        st.write("---")
        
        filtered_games = {k: v for k, v in GAMES_DB.items() if selected_type == "Все" or v["type"] == selected_type}
        
        cols = st.columns(3)
        for i, (name, data) in enumerate(filtered_games.items()):
            with cols[i % 3]:
                st.markdown(f'''
                <div class="game-card">
                    <div class="game-icon">{data['icon']}</div>
                    <h4>{name}</h4>
                    <p>{data['type']} • {data['req']}</p>
                </div>
                ''', unsafe_allow_html=True)
                if st.button("Подробнее", key=f"btn_{name}"):
                    st.session_state.selected_game = name
                    st.rerun()
    else:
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
