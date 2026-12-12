import streamlit as st

st.set_page_config(page_title="Игровой Компаньон", page_icon="🎲", layout="wide")

# Инициализация состояния
if 'endless_winter_round' not in st.session_state:
    st.session_state.endless_winter_round = 1
if 'robinson_health' not in st.session_state:
    st.session_state.robinson_health = 10
if 'robinson_morale' not in st.session_state:
    st.session_state.robinson_morale = 5

st.sidebar.title("🎲 Игровой Компаньон")
menu = st.sidebar.radio("Выберите игру:", ["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм"])

if menu == "Главная":
    st.title("Добро пожаловать в Игровой Компаньон!")
    st.write("Этот помощник создан для упрощения настольных игр. Выберите игру в меню слева.")
    st.image("https://img.icons8.com/color/480/dice.png", width=150)

elif menu == "Вечная зима":
    st.title("🏔️ Вечная зима: Палеоиндейцы")
    st.header(f"Раунд: {st.session_state.endless_winter_round}")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Еда", st.number_input("Еда", 0, 100, 5, key="ew_food"))
    with col2:
        st.metric("Орудия", st.number_input("Орудия", 0, 100, 3, key="ew_tools"))
    with col3:
        st.metric("Очки труда", st.number_input("Очки труда", 0, 100, 10, key="ew_labor"))
    
    if st.button("Следующий раунд"):
        st.session_state.endless_winter_round += 1
        st.rerun()
    
    st.subheader("Фазы раунда:")
    st.info("1. Размещение рабочих\n2. Добыча ресурсов\n3. Подготовка к затмению\n4. Затмение (подсчёт влияния)")

elif menu == "Робинзон Крузо":
    st.title("🏝️ Робинзон Крузо")
    
    col1, col2 = st.columns(2)
    with col1:
        st.session_state.robinson_health = st.slider("Здоровье", 0, 20, st.session_state.robinson_health)
    with col2:
        st.session_state.robinson_morale = st.slider("Мораль", 0, 10, st.session_state.robinson_morale)
    
    st.subheader("Чек-лист фаз:")
    st.checkbox("1. События", key="r_events")
    st.checkbox("2. Моральный дух", key="r_morale")
    st.checkbox("3. Добыча", key="r_gather")
    st.checkbox("4. Действия", key="r_actions")
    st.checkbox("5. Погода", key="r_weather")
    st.checkbox("6. Ночь", key="r_night")
    
    if st.button("Сбросить чек-лист"):
        for key in ["r_events", "r_morale", "r_gather", "r_actions", "r_weather", "r_night"]:
            st.session_state[key] = False
        st.rerun()

elif menu == "Тейбл Тайм":
    st.title("🎲 Тейбл Тайм")
    
    game = st.selectbox("Выберите игру из сборника:", ["Импродор", "Яцзы", "Пароль", "Сундучки"])
    
    if game == "Импродор":
        st.info("Игра на импровизацию. Придумывайте истории по заданным словам.")
        if st.button("Случайное слово"):
            import random
            words = ["Космос", "Пират", "Дракон", "Шпион", "Робот", "Магия", "Ковбой", "Зомби"]
            st.success(f"Ваше слово: **{random.choice(words)}**")
    elif game == "Яцзы":
        st.info("Покер на костях. Бросайте 5 кубиков и собирайте комбинации.")
        if st.button("Бросить кости"):
            import random
            dice = [random.randint(1, 6) for _ in range(5)]
            st.success(f"Выпало: {dice}")
    elif game == "Пароль":
        st.info("Игра на объяснение слов. Один объясняет, другие угадывают.")
    elif game == "Сундучки":
        st.info("Игра на память и внимание. Собирайте сокровища.")
