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
    st.title("🎲 Тейбл Тайм")
    
    # Сессии для выбора игры
    if 'selected_game' not in st.session_state: st.session_state.selected_game = None
    
    # Если игра выбрана — показываем правила
    if st.session_state.selected_game:
        game = st.session_state.selected_game
        
        if st.button("← Назад к списку игр"):
            st.session_state.selected_game = None
            st.rerun()
            
        st.title(f"🎲 {game}")
        st.divider()
        
        # База правил (только для тех игр, которые я знаю)
        RULES = {
            "Бонжур, мадам!": "Реагируйте на карты: Король - честь, Туз - хлопок, Дама - 'Бонжур', Валет - 'Пардон'. Кто ошибся - забирает карты из центра.",
            "Сундучки": "Собирайте 4 карты одного достоинства, спрашивая их у других игроков. Побеждает тот, кто соберет больше сундучков.",
            "Яцзы": "Бросайте 5 кубиков до 3 раз. Записывайте комбинации в таблицу. Побеждает тот, у кого больше очков.",
            "Крокодил": "Один игрок рисует слово, остальные угадывают. Нельзя писать буквы и цифры.",
            "Мафия": "Раздайте роли (Мирные, Мафия, Комиссар). Ночью мафия убивает, днем все голосуют.",
            "Импродор": "Ведущий задает сцену. Игроки импровизируют. Используйте кубик для проверки успеха действий.",
            "Пароль": "Один игрок видит слово и объясняет его, не называя однокоренных. Остальные угадывают.",
            "Контакт": "Ведущий загадывает слово. Игроки пытаются его угадать, подсказывая ассоциации.",
            "Бум": "Игроки называют слова на заданную тему на скорость. Кто замешкался - проиграл."
        }
        
        if game in RULES:
            st.info(RULES[game])
        else:
            st.warning("Правила для этой игры пока не добавлены.")
            
        if game == "Яцзы":
            if st.button("🎲 Бросить кубики"):
                import random
                dice = [random.randint(1, 6) for _ in range(5)]
                st.markdown(f"<h1 style='text-align: center; color: #7b2cbf;'>{' '.join(str(d) for d in dice)}</h1>", unsafe_allow_html=True)
                
    else:
        # Если игра не выбрана — показываем сезоны и карточки
        
        # CSS для карточек (если еще нет)
        st.markdown("""
        <style>
            .game-card {
                background: #151a24; border: 1px solid #222a38; border-radius: 12px;
                padding: 15px; text-align: center; height: 180px; 
                display: flex; flex-direction: column; justify-content: center; align-items: center;
                transition: 0.3s; cursor: pointer;
            }
            .game-card:hover { border-color: #7b2cbf; transform: translateY(-3px); }
            .game-card h4 { margin: 10px 0 5px 0; font-size: 16px; color: #fff; }
            .game-card p { margin: 0; font-size: 12px; color: #888; }
            .game-icon { font-size: 40px; }
        </style>
        """, unsafe_allow_html=True)
        
        # Сезоны в виде вкладок
        season = st.radio("Выберите сезон:", ["Сезон 1", "Сезон 2", "Сезон 3"], horizontal=True)
        st.write("---")
        
        # База игр по сезонам (те 9 игр)
        SEASONS = {
            "Сезон 1": [
                ("Бонжур, мадам!", "🃏", "Реакция"),
                ("Сундучки", "🧰", "Сеты"),
                ("Яцзы", "🎲", "Кости")
            ],
            "Сезон 2": [
                ("Крокодил", "🐊", "Рисование"),
                ("Мафия", "🕵️", "Социальная"),
                ("Импродор", "🎭", "Импровизация")
            ],
            "Сезон 3": [
                ("Пароль", "🗣️", "Ассоциации"),
                ("Контакт", "🔗", "Ассоциации"),
                ("Бум", "💣", "Скорость")
            ]
        }
        
        current_games = SEASONS.get(season, [])
        
        # Вывод игр в сетке
        cols = st.columns(3)
        for i, (name, icon, gtype) in enumerate(current_games):
            with cols[i % 3]:
                st.markdown(f"""
                <div class="game-card">
                    <div class="game-icon">{icon}</div>
                    <h4>{name}</h4>
                    <p>{gtype}</p>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("Подробнее", key=f"btn_{name}"):
                    st.session_state.selected_game = name
                    st.rerun()
