import streamlit as st
import random

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# --- ИНИЦИАЛИЗАЦИЯ СОСТОЯНИЯ ---
if 'ew_round' not in st.session_state: st.session_state.ew_round = 1
if 'r_health' not in st.session_state: st.session_state.r_health = 10
if 'r_morale' not in st.session_state: st.session_state.r_morale = 5

# --- БОКОВОЕ МЕНЮ ---
st.sidebar.title("🎲 Компаньон")
# Инициализация выбора
if 'menu_choice' not in st.session_state:
    st.session_state.menu_choice = "Главная"
# Если пользователь нажал на карточку, меняем выбор
menu = st.sidebar.radio("Выберите игру:", ["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"], index=["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"].index(st.session_state.menu_choice))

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
    st.write("Выбери игру, чтобы начать. Или воспользуйся меню слева.")
    
    # Создаем сетку для карточек (3 колонки)
    col1, col2, col3, col4 = st.columns(4)
    
    # Карточки игр (используем markdown с HTML для красоты)
    with col1:
        st.markdown("""
        <div style="background: #1e2129; padding: 20px; border-radius: 12px; border: 2px solid #8ecae6; text-align: center; height: 200px;">
            <h1>🏔️</h1>
            <h3>Вечная зима</h3>
            <p style="font-size: 14px; color: #aaa;">Трекер ресурсов и фаз</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Открыть", key="btn_ew"):
            st.session_state.menu_choice = "Вечная зима"
            st.rerun()
            
    with col2:
        st.markdown("""
        <div style="background: #1e2129; padding: 20px; border-radius: 12px; border: 2px solid #d4a373; text-align: center; height: 200px;">
            <h1>🏝️</h1>
            <h3>Робинзон</h3>
            <p style="font-size: 14px; color: #aaa;">Трекер здоровья и морали</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Открыть", key="btn_r"):
            st.session_state.menu_choice = "Робинзон Крузо"
            st.rerun()
            
    with col3:
        st.markdown("""
        <div style="background: #1e2129; padding: 20px; border-radius: 12px; border: 2px solid #ffb703; text-align: center; height: 200px;">
            <h1>🎲</h1>
            <h3>Тейбл Тайм</h3>
            <p style="font-size: 14px; color: #aaa;">Мини-игры на вечер</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Открыть", key="btn_t"):
            st.session_state.menu_choice = "Тейбл Тайм"
            st.rerun()
            
    with col4:
        st.markdown("""
        <div style="background: #1e2129; padding: 20px; border-radius: 12px; border: 2px dashed #555; text-align: center; height: 200px; opacity: 0.5;">
            <h1>➕</h1>
            <h3>Скоро...</h3>
            <p style="font-size: 14px; color: #aaa;">Новые игры в разработке</p>
        </div>
        """, unsafe_allow_html=True)

# --- ВЕЧНАЯ ЗИМА ---
elif menu == "Вечная зима":
    st.title("🏔️ Вечная зима: Палеоиндейцы")
    
    # Инициализация фазы
    if 'ew_phase' not in st.session_state: st.session_state.ew_phase = 1
    
    st.markdown(f"### 📅 Раунд: {st.session_state.ew_round} | Фаза: {st.session_state.ew_phase}/4")
    
    # Прогресс-бар
    st.progress(st.session_state.ew_phase / 4)
    
    # Кнопка управления фазой
    if st.button("Следующая фаза ➡️"):
        if st.session_state.ew_phase < 4:
            st.session_state.ew_phase += 1
        else:
            st.session_state.ew_phase = 1
            st.session_state.ew_round += 1
        st.rerun()

    st.divider()
    
    # Отображение текущей фазы
    phases = {
        1: ("🌲 Размещение рабочих", "Отправьте рабочих на гексы для сбора ресурсов. Стоимость размещения зависит от трека холода."),
        2: ("🔥 Добыча и действия", "Активируйте эффекты гексов, разожгите костры, постройте здания и принесите подношения."),
        3: ("🌑 Подготовка к затмению", "Все игроки подсчитывают влияние на треках. Сбросьте рабочих."),
        4: ("✨ Затмение", "Подсчитайте очки почитания за идолов и подношения. Проверьте условия конца игры.")
    }
    st.info(f"**{phases[st.session_state.ew_phase][0]}**\n\n{phases[st.session_state.ew_phase][1]}")
    
    st.divider()
    st.markdown("### 👥 Игроки и их ресурсы")
    
    # Настройка игроков
    num_players = st.number_input("Сколько игроков?", 1, 4, 2, key="ew_num_p")
    cols = st.columns(num_players)
    
    for i, col in enumerate(cols):
        with col:
            st.markdown(f"**Игрок {i+1}**")
            st.selectbox(f"Племя", ["Тундра", "Леса", "Степь", "Побережье"], key=f"ew_tribe_{i}")
            st.number_input("🍖 Еда", 0, 50, 5, key=f"ew_food_{i}")
            st.number_input("🛠️ Орудия", 0, 50, 3, key=f"ew_tools_{i}")
            st.number_input("✋ Труд", 0, 50, 10, key=f"ew_labor_{i}")

# --- РОБИНЗОН КРУЗО ---
elif menu == "Робинзон Крузо":
    st.title("🏝️ Робинзон Крузо")
    
    # Инициализация
    if 'r_round' not in st.session_state: st.session_state.r_round = 1
    if 'r_phase' not in st.session_state: st.session_state.r_phase = 1
    
    # Настройка сценария
    scenario = st.selectbox("Выберите сценарий:", ["1. Потерпевшие кораблекрушение (Легко)", "2. Проклятый остров (Средне)", "3. Вулкан (Сложно)"])
    
    st.divider()
    
    st.markdown(f"### 📅 Раунд: {st.session_state.r_round} | Фаза: {st.session_state.r_phase}/6")
    st.progress(st.session_state.r_phase / 6)
    
    # Кнопка управления фазой
    if st.button("Выполнить фазу и перейти к следующей ➡️"):
        if st.session_state.r_phase < 6:
            st.session_state.r_phase += 1
        else:
            st.session_state.r_phase = 1
            st.session_state.r_round += 1
        st.rerun()

    # Подсказка по текущей фазе
    r_phases = {
        1: ("🃏 1. События", "Возьмите верхнюю карту Событий и примените её эффект. Проверьте, не сработали ли особые правила сценария."),
        2: ("🌧️ 2. Погода", "Бросьте кубик погоды. Примените эффект (дождь, шторм и т.д.)."),
        3: ("🪵 3. Добыча", "Разместите фигурки на клетках добычи. Соберите дерево, еду и меха."),
        4: ("🛠️ 4. Действия", "Используйте лагерь и выполняйте действия (строительство, исследование, охота)."),
        5: ("🍖 5. Ночь", "Покормите лагерь. Если не хватит еды — потеряйте здоровье. Проверьте моральный дух."),
        6: ("☀️ 6. Новый день", "Сбросьте маркеры, передвиньте фигурки обратно в лагерь. Подготовьтесь к новому раунду.")
    }
    st.success(f"**{r_phases[st.session_state.r_phase][0]}**\n\n{r_phases[st.session_state.r_phase][1]}")
    
    st.divider()
    st.markdown("### ❤️ Состояние лагеря")
    col1, col2 = st.columns(2)
    with col1: st.session_state.r_health = st.slider("Здоровье (Жизни)", 0, 20, st.session_state.r_health)
    with col2: st.session_state.r_morale = st.slider("Моральный дух", 0, 10, st.session_state.r_morale)

# --- ТЕЙБЛ ТАЙМ (С РАЗДЕЛЕНИЕМ ПО СЕЗОНАМ) ---

elif menu == "Тейбл Тайм":
    st.title("🎲 Тейбл Тайм (Справочник игр)")
    st.write("Выберите игру из шоу, чтобы узнать правила или воспользоваться помощником.")

    # Список всех игр по сезонам
    games_by_season = {
        "Сезон 1": ["Бонжур, мадам", "Шляпа", "Перудо", "Лото", "Пароль", "Верю — Не верю", "Кубики", "Чапаев"],
        "Сезон 2": ["Звуковая викторина", "Мемо", "Пуговки", "Король — Говно", "Контакт", "Пальма", "Шагай наадан", "Чёт — Нечёт"],
        "Сезон 3": ["Сад магнитов", "Сундучки", "На ощупь", "Нарисуй фильм", "Карточки", "От 1 до 12", "На букву", "Гора камней"],
        "Сезон 4": ["Четыре вопроса", "Сто клеток", "Куча мала", "Два слова", "Найди число", "Не крестики, не нолики", "Скачки", "Коалиция"],
        "Сезон 5": ["Коалиция (2)", "Я так вижу", "Яцзы", "Тейбловский тайм", "Силуэт", "Я бы сдул", "Холодно — Горячо", "Пазлы"],
        "Сезон 6": ["Импродор", "Что тут есть?", "Сторителлинг", "Порядок", "Бинго", "Шестая серия", "Седьмая серия", "Восьмая серия"],
        "Сезон 7": ["Выпуск 1", "Выпуск 2", "Выпуск 3", "Выпуск 4", "Выпуск 5", "Выпуск 6", "Выпуск 7", "Выпуск 8"],
        "Сезон 8": ["Выпуск 1", "Выпуск 2", "Выпуск 3", "Выпуск 4", "Выпуск 5", "Выпуск 6", "Выпуск 7", "Выпуск 8"],
        "Сезон 9": ["Выпуск 1", "Выпуск 2", "Выпуск 3", "Выпуск 4", "Выпуск 5", "Выпуск 6", "Выпуск 7", "Выпуск 8"]
    }

    season = st.selectbox("Выберите сезон:", list(games_by_season.keys()))
    game = st.selectbox("Выберите игру:", games_by_season[season])
    
    st.divider()
    st.subheader(f"🎮 {game}")
    
    # Мини-помощники для конкретных игр
    if game == "Импродор":
        st.info("Игра на импровизацию. Вытягивайте случайные слова и придумывайте с ними историю.")
        if st.button("Случайное слово"):
            import random
            words = ["Космос", "Пират", "Дракон", "Шпион", "Робот", "Магия", "Ковбой", "Зомби", "Вампир", "Клоун"]
            st.success(f"Ваше слово: **{random.choice(words)}**")
    elif game == "Яцзы":
        st.info("Покер на костях. Бросайте 5 кубиков и собирайте комбинации.")
        if st.button("Бросить кости"):
            import random
            dice = [random.randint(1, 6) for _ in range(5)]
            st.success(f"Выпало: {dice}")
    elif game in ["Пароль", "Контакт", "Шляпа"]:
        st.info("Игра на объяснение слов. Один объясняет, другие угадывают.")
        if st.button("Сгенерировать слово для объяснения"):
            import random
            words = ["Яблоко", "Космос", "Любовь", "Дракон", "Компьютер", "Солнце", "Машина", "Книга"]
            st.success(f"Объясните слово: **{random.choice(words)}**")
    elif game == "Пуговки" or game == "Мемо":
        st.info("Игра на память и внимание. Найдите пары.")
    else:
        st.info("Правила этой игры можно найти в книжке, которая шла в комплекте с коробкой.")

    st.divider()
    st.caption("Список игр основан на данных телешоу «Тейбл Тайм».")
