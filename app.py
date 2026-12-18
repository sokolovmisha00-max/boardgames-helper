import html
import json
import random
from datetime import date, datetime
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Игровой Компаньон",
    page_icon="🎲",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# ДАННЫЕ ПРИЛОЖЕНИЯ
# ---------------------------------------------------------------------------

MENU = ["Главная", "Вечная зима", "Робинзон Крузо", "Тейбл Тайм", "Журнал партий", "Профили игроков", "Моя коллекция", "Герои"]

NAV_ICONS = {
    "Главная": "🏠",
    "Вечная зима": "🏔️",
    "Робинзон Крузо": "🏝️",
    "Тейбл Тайм": "🎲",
    "Журнал партий": "📅",
    "Профили игроков": "👥",
    "Моя коллекция": "📚",
    "Герои": "🗺️"
,
    "рофили игроков": "👤"
}

THEMES = {
    "Главная": {
        "accent": "#7b2cbf",
        "accent2": "#c77dff",
        "rgb": "123,44,191",
        "on_accent": "#ffffff",
        "bg": "#0b0e14",
        "bg_top": "#0d1018",
    },
    "Вечная зима": {
        "accent": "#8ecae6",
        "accent2": "#4ea8de",
        "rgb": "142,202,230",
        "on_accent": "#04121c",
        "bg": "#0a111a",
        "bg_top": "#0c1825",
    },
    "Робинзон Крузо": {
        "accent": "#d4a373",
        "accent2": "#e9c46a",
        "rgb": "212,163,115",
        "on_accent": "#1c130a",
        "bg": "#120e0a",
        "bg_top": "#181109",
    },
    "Тейбл Тайм": {
        "accent": "#ffb703",
        "accent2": "#fb8500",
        "rgb": "255,183,3",
        "on_accent": "#1a1400",
        "bg": "#100d06",
        "bg_top": "#171106",
    },
    "Журнал партий": {
        "accent": "#2ec4b6",
        "accent2": "#7ee8d8",
        "rgb": "46,196,182",
        "on_accent": "#041412",
        "bg": "#091311",
        "bg_top": "#0d1a18",
    },
    "Моя коллекция": {
        "accent": "#ffb703",
        "accent2": "#ffd166",
        "rgb": "255,183,3",
        "on_accent": "#0b0e14",
        "bg": "#0b0e14",
        "bg_top": "#0d1018",
    },
    "Герои": {
        "accent": "#e63946",
        "accent2": "#ff4d5a",
        "rgb": "230,57,70",
        "on_accent": "#ffffff",
        "bg": "#0b0e14",
        "bg_top": "#0d1018",
    },
    "Профили игроков": {
        "accent": "#6c5ce7",
        "accent2": "#a29bfe",
        "rgb": "108,92,231",
        "on_accent": "#ffffff",
        "bg": "#0b0e14",
        "bg_top": "#0d1018",
    },
}

HOME_GAMES = [
    {
        "key": "ew",
        "icon": "🏔️",
        "title": "Вечная зима",
        "desc": "Веди племя сквозь холод: ресурсы, фазы и раунды в одном трекере.",
        "tags": ["Ресурсы", "Фазы"],
        "menu": "Вечная зима",
    },
    {
        "key": "rc",
        "icon": "🏝️",
        "title": "Робинзон Крузо",
        "desc": "Выживание на острове: события, погода, добыча и ночёвки в лагере.",
        "tags": ["6 фаз", "Лагерь"],
        "menu": "Робинзон Крузо",
    },
    {
        "key": "tt",
        "icon": "🎲",
        "title": "Тейбл Тайм",
        "desc": "Мини-игры на вечер: сезоны, серии и правила всегда под рукой.",
        "tags": ["4 сезона", "Правила"],
        "menu": "Тейбл Тайм",
    },
]

TRIBES = ["Тундра", "Леса", "Степь", "Побережье"]

EW_PHASES = {
    1: ("🌲", "Размещение рабочих", "Отправьте рабочих на гексы для сбора ресурсов. Стоимость размещения зависит от трека холода."),
    2: ("🔥", "Добыча и действия", "Активируйте эффекты гексов, разожгите костры, постройте здания и принесите подношения."),
    3: ("🌑", "Подготовка к затмению", "Все игроки подсчитывают влияние на треках. Сбросьте рабочих."),
    4: ("✨", "Затмение", "Подсчитайте очки почитания за идолов и подношения. Проверьте условия конца игры."),
}

R_PHASES = {
    1: ("🃏", "События", "Возьмите верхнюю карту Событий и примените её эффект. Проверьте особые правила сценария."),
    2: ("🌧️", "Погода", "Бросьте кубик погоды. Примените эффект (дождь, шторм и т.д.)."),
    3: ("🪵", "Добыча", "Разместите фигурки на клетках добычи. Соберите дерево, еду и меха."),
    4: ("🛠️", "Действия", "Используйте лагерь и выполняйте действия (строительство, исследование, охота)."),
    5: ("🍖", "Ночь", "Покормите лагерь. Если не хватит еды — потеряйте здоровье. Проверьте моральный дух."),
    6: ("☀️", "Новый день", "Сбросьте маркеры, передвиньте фигурки обратно в лагерь. Подготовьтесь к новому раунду."),
}

EPISODES = {
    "Сезон 1": [
        "Бонжур, мадам! - Пардон, мсье!", "Шляпа", "Перудо", "Лото", "Пароль", "Верю - Не верю", "Кубики", "Чапаев"
    ],
    "Сезон 2": [
        "Звуковая викторина", "Мемо", "Пуговки", "Король - Говно", "Контакт", "Пальма", "Шагай наадан", "Чёт - Нечёт"
    ],
    "Сезон 3": [
        "Сад магнитов", "Сундучки", "На ощупь", "Нарисуй фильм", "Карточки", "От 1 до 12", "На букву", "Гора камней"
    ],
    "Сезон 4": [
        "Четыре вопроса", "Сто клеток", "Куча мала", "Два слова", "Найди число", "Не крестики, не нолики", "Скачки", "Коалиция"
    ],
            "Сезон 5": ["Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено"],
            "Сезон 6": ["Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено"],
            "Сезон 7": ["Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено"],
            "Сезон 8": ["Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено"],
            "Сезон 9": ["Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено", "Не заполнено"],
            "Классика": ["Каркассон", "Манчкин", "Колонизаторы", "Билет на поезд", "Диксит", "Авалон"],
}

RULES = {
    "Бонжур, мадам!": "Реагируйте на карты: Король — честь, Туз — хлопок, Дама — «Бонжур», Валет — «Пардон». Кто ошибся — забирает карты из центра.",
    "Сундучки": "Собирайте 4 карты одного достоинства, спрашивая их у других игроков. Побеждает тот, кто соберёт больше сундучков.",
    "Яцзы": "Бросайте 5 кубиков до 3 раз. Записывайте комбинации в таблицу. Побеждает тот, у кого больше очков.",
    "Крокодил": "Один игрок рисует слово, остальные угадывают. Нельзя писать буквы и цифры.",
    "Мафия": "Раздайте роли. Ночью мафия убивает, днём все голосуют.",
    "Импродор": "Ведущий задаёт сцену. Игроки импровизируют.",
    "Пароль": "Один игрок объясняет слово, не называя однокоренных. Остальные угадывают.",
    "Контакт": "Ведущий загадывает слово. Игроки подсказывают ассоциации и ловят контакт с другими игроками.",
    "Лото": "Игроки получают карточки с числами. Ведущий вытягивает бочонки. Кто первым закроет все числа — победил.",
    "Шляпа": "Игроки объясняют слова, используя разные ограничения (например, только жесты или только синонимы).",
}

GAME_ICONS = {
    "Бонжур, мадам! - Пардон, мсье!": "🎩",
    "Шляпа": "👒",
    "Перудо": "🎲",
    "Лото": "🎟️",
    "Пароль": "🔤",
    "Верю - Не верю": "🤥",
    "Кубики": "⚄",
    "Чапаев": "⚪",
    "Звуковая викторина": "🎵",
    "Мемо": "🃏",
    "Пуговки": "🔘",
    "Король - Говно": "👑",
    "Контакт": "🤝",
    "Пальма": "🌴",
    "Шагай наадан": "🦴",
    "Чёт - Нечёт": "🔢",
    "Сад магнитов": "🧲",
    "Сундучки": "📦",
    "На ощупь": "✋",
    "Нарисуй фильм": "🎬",
    "Карточки": "🃏",
    "От 1 до 12": "🔢",
    "На букву": "🔤",
    "Гора камней": "🪨",
    "Четыре вопроса": "❓",
    "Сто клеток": "🔲",
    "Куча мала": "🗂️",
    "Два слова": "💬",
    "Найди число": "🔍",
    "Не крестики, не нолики": "⭕",
    "Скачки": "🐎",
    "Коалиция": "🤝",
}

FALLBACK_ICONS = ["🎯", "🃏", "🎲", "🧩", "🏆", "🕹️"]

# База коллекции (используется во вкладках "Моя коллекция" и "Журнал партий")
# База коллекции
COLLECTION = {
    "🦸 Unmatched": ["Tom 1", "Робин Гуд Бингфут", "Удивительные приключения", "Удары судьбы", "Шапочка Беовульф", "Дедпул и Брюс Ли", "Tom 3", "Джин и Гудини (подарок)", "Тирекс"],
    "⚔️ Дуэльки": ["Покорение Марса: Экспедиция Арес", "7 Чудес Дуэль (продал за 1700)", "Золотой Век", "Берсерк", "Берсерк: Герои"],
    "🎭 Пати / Вечеринки": ["Манипуляции (подарок)", "Крокодил (подарок)", "ТимТоп", "Остров сокровищ (ПНП)"],
    "🌍 Кооперативные": ["Карточный Ужас Аркхема", "Запретный остров", "Кинфайр: Предания", "Пандемия", "Крутое пике", "Робинзон Крузо"],
    "🏛️ Абстракты": ["Добро пожаловать на Луну", "Акрополис (продал за 1400)", "Тайники", "Бумажные кварталы"],
    "🌌 Евро": ["Покорение Марса: Экспедиция Арес", "Вечная зима"],
    "🃏 Соло": ["Картавентура", "Исторический детектив", "Ещё 1 без названия"],
    "⚔️ Побиться": ["Звёздные империи: Фронтир", "Нуар. Майор Гром", "Манчкин Русский (подарок)", "За бортом", "Кольт Экспресс"],
    "🎲 Допы": ["Путь в Каркозу", "Картавентура 2 Винланд (подарок)", "Протекторы Кинфайр"],
    "✨ Хотелки": ["Эволюция (пока нет)"]
}

COLLECTION_GAMES = sorted({g for games in COLLECTION.values() for g in games})


JOURNAL_FILE = Path(__file__).resolve().parent / "games_journal.json"
PLAYERS_FILE = Path(__file__).resolve().parent / "players.json"
DEFAULT_AVATARS = ["🎲", "🦊", "🐺", "🦉", "🐙", "🐻", "🐼", "🦁", "🐯", "🐸", "🐵", "🦄"]


def load_journal() -> list[dict]:
    """Загружает журнал партий из JSON-файла в папке проекта."""
    if "game_journal" not in st.session_state:
        entries: list[dict] = []
        try:
            if JOURNAL_FILE.exists():
                data = json.loads(JOURNAL_FILE.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    entries = [item for item in data if isinstance(item, dict)]
        except (OSError, ValueError):
            entries = []
        st.session_state.game_journal = entries
    return st.session_state.game_journal


def save_journal(entries: list[dict]) -> None:
    """Сохраняет журнал и в session_state, и в JSON-файл."""
    st.session_state.game_journal = entries
    try:
        JOURNAL_FILE.write_text(
            json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    except OSError:
        st.warning("Не удалось записать журнал в файл — данные сохранены только в этой сессии.")


def load_players() -> list[dict]:
    """Загружает список игроков из отдельного JSON-файла."""
    if "players_list" not in st.session_state:
        players: list[dict] = []
        try:
            if PLAYERS_FILE.exists():
                data = json.loads(PLAYERS_FILE.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    players = [
                        {"name": str(p.get("name", "")).strip(), "avatar": str(p.get("avatar", "")).strip() or "🎲"}
                        for p in data if isinstance(p, dict) and str(p.get("name", "")).strip()
                    ]
        except (OSError, ValueError):
            players = []
        st.session_state.players_list = players
    return st.session_state.players_list


def save_players(players: list[dict]) -> None:
    """Сохраняет список игроков в session_state и JSON-файл."""
    st.session_state.players_list = players
    try:
        PLAYERS_FILE.write_text(
            json.dumps(players, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    except OSError:
        st.warning("Не удалось записать список игроков в файл — данные сохранены только в этой сессии.")


# База КРАТКИХ правил (Цель / Ход / Важно — в едином стиле сайта)
QUICK_RULES = {
    "Вечная зима": {
        "icon": "🏔️",
        "Цель": "Набрать больше всех очков почитания за 4 раунда.",
        "Ход": "Выставляешь рабочего на колонку действия — выполняешь серию действий: лагеря, охота, строительство, подношения идолам.",
        "Конец": "После 4-го раунда подсчёт очков. В соло-игре кочевники ходят по стрелкам на картах.",
    },
    "Робинзон Крузо": {
        "icon": "🏝️",
        "Цель": "Выжить всем вместе и выполнить цель сценария.",
        "Ход": "6 фаз:\n1) События (карта).\n2) Моральный дух.\n3) Добыча (еда/дерево).\n4) Действия (стройка, исследование).\n5) Погода (кубики).\n6) Ночь (кормёжка, сон).",
        "Важно": "Если хотя бы один персонаж погиб или цель не достигнута — все проиграли.",
    },
    "Пандемия": {
        "icon": "🌍",
        "Цель": "Изобрести лекарства от всех 4 болезней, пока не случилось 8 вспышек или не кончились кубики болезней.",
        "Ход": "4 действия: перемещение (машина/паром/самолёт), построить станцию, вылечить болезнь (убрать кубик), обменяться картами, изобрести лекарство (сбросить 5 карт одного цвета на станции).",
        "Важно": "После действий добираешь 2 карты. Если в руке больше 7 — сбрасываешь лишние.",
    },
    "Запретный остров": {
        "icon": "🏝️",
        "Цель": "Собрать 4 артефакта и сбежать на вертолёте, пока остров не утонул.",
        "Ход": "До 3 действий: перемещение, осушение плитки, передача/получение артефакта.",
        "Важно": "Остров тонет после каждого хода — переворачиваются плитки.",
    },
    "Карточный Ужас Аркхема": {
        "icon": "🃏",
        "Цель": "Пройти сценарий, собрав улики и не набрав 8 жетонов безысходности.",
        "Ход": "4 фазы:\n1) Миф (контакты с неведомым).\n2) Сыщики (3 действия каждый).\n3) Враги (двигаются и атакуют).\n4) Передышка (обновление карт, добор).",
        "Важно": "Каждое решение влияет на дальнейшие события кампании.",
    },
    "Манчкин": {
        "icon": "⚔️",
        "Цель": "Первым достичь 10 уровня.",
        "Ход": "Вышибаешь дверь, встречаешь монстра. Если не можешь победить — просишь помощи (за долю) или сбегаешь. После боя берёшь сокровища.",
        "Важно": "В конце хода на руке не больше 5 карт. Лишние — продай, сбрось или отдай «От щедрот» манчкину с наименьшим уровнем.",
    },
    "Крокодил": {
        "icon": "🎭",
        "Цель": "Команда должна набрать 121 очко.",
        "Ход": "Игрок вытягивает карточку и объясняет/показывает задания. За 1 минуту команда должна угадать 2 задания.",
        "Очки": "Существительное — 1, глагол — 1, персонаж — 2, фильм — 3, пословица — 4 (за объяснение). За показ — больше.",
    },
    "Каркассон": {
        "icon": "🏰",
        "Цель": "Набрать больше очков за завершённые города, дороги, монастыри и поля.",
        "Ход": "1) Выложи жетон ландшафта, соединив стороны. 2) Размести миплета в город, на дорогу, в монастырь или на поле. 3) Заверши объект и получи очки.",
        "Важно": "Нельзя достраивать уже завершённые объекты. В конце игры незавершённые объекты дают меньше очков.",
    },
    "Диксит": {
        "icon": "🎨",
        "Цель": "Набрать 30 очков (или больше всех, когда закончатся карты).",
        "Ход": "Рассказчик выкладывает карту и даёт подсказку. Остальные выбирают одну из своих карт. Все голосуют, кроме рассказчика, затем открывают карты.",
        "Очки": "Рассказчик получает очки, если кто-то угадал его карту. Угадавшие получают очки за правильный выбор; лишние голоса дают очки рассказчику.",
        "Важно": "Подсказка не должна быть слишком явной — иначе все угадают сразу.",
    },
    "Авалон": {
        "icon": "🗡️",
        "Цель": "Добрые: выполнить 3 миссии. Злые: провалить 3 миссии или убить Мерлина.",
        "Ход": "Ночью злые выбирают цель (убийство/проверка). Днём текущий лидер назначает команду, все голосуют, затем команда решает «успех» или «провал». Лидер передаётся по кругу.",
        "Важно": "Злые знают друг друга, но не знают Мерлина; добрые не знают, кто злые. Голосование за команду — тоже часть игры.",
    },
    "Колонизаторы": {
        "icon": "🏘️",
        "Цель": "Первым набрать 10 очков (победные очки за города, дороги и карты развития).",
        "Ход": "1) Брось 2 кубика — получите ресурсы все игроки. 2) Строй дорогу, поселение или город либо купи карту развития. 3) Торгуйте с другими игроками или банком.",
        "Важно": "При броске 7 игрок с более чем 7 картами сбрасывает половину, а выпавший игрок ворует ресурс у соседа.",
    },
    "Билет на поезд": {
        "icon": "🚂",
        "Цель": "Набрать больше очков за построенные маршруты и выполненные билеты.",
        "Ход": "За ход сделай одно из трёх: возьми две карты вагонов, возьми вагон из банка или заявить маршрут, сбросив нужные карты.",
        "Важно": "На руке не больше 4 карт; за ход можно взять только одну карту из открытых пяти. Незавершённые билеты дают штраф в конце.",
    },
    "Мафия": {
        "icon": "🌙",
        "Цель": "Горожане: вычислить и убить всю мафию. Мафия: сравняться с городом по числу игроков.",
        "Ход": "Ночь: мафия выбирает жертву, комиссар проверяет игрока, дон даёт «выстрел». День: обсуждение и голосование — удалённый открывает роль.",
        "Важно": "Ведущий не раскрывает роли ночью; днём говорит только от имени игрока, которого разбудил.",
    },
    "Лото": {
        "icon": "🎟️",
        "Цель": "Первым закрыть все числа на своей карточке.",
        "Ход": "Ведущий вытягивает бочонок и называет число. Игроки, у кого оно есть, зачёркивают его.",
        "Важно": "Кто первым закрыл карточку, кричит «Лото!» — игру останавливают и проверяют карточку.",
    },
    "Шляпа": {
        "icon": "👒",
        "Цель": "Угадать как можно больше слов за отведённые раунды.",
        "Ход": "Объясняющий достаёт слово и объясняет его одним словом, жестом или описанием — по правилу текущего раунда. Команда угадывает.",
        "Важно": "Нельзя использовать однокоренные слова, цифры и буквы в объяснении.",
    },
    "Яцзы": {
        "icon": "🎲",
        "Цель": "Набрать больше всех очков за 13 раундов.",
        "Ход": "Бросай 5 кубиков до 3 раз, оставляя нужные, затем запиши одну из комбинаций в таблицу.",
        "Важно": "Каждая комбинация заполняется только один раз; пропуск тоже считается как 0.",
    },
    "Бонжур, мадам!": {
        "icon": "🎩",
        "Цель": "Первым избавиться от всех карт.",
        "Ход": "Игроки по очереди сбрасывают карты, реагируя на предыдущую: Король — «честь», Туз — «хлопок», Дама — «Бонжур», Валет — «Пардон».",
        "Важно": "Кто ошибся или промедлил — забирает карты из центра.",
    },
    "Сундучки": {
        "icon": "📦",
        "Цель": "Собрать больше всех сундучков — по 4 карты одного достоинства.",
        "Ход": "Ходящий спрашивает у другого игрока карту нужного достоинства. При удаче продолжает ход.",
        "Важно": "Собранный сундучок выкладывается на стол и больше в нём участвовать нельзя.",
    },
    "Контакт": {
        "icon": "🤝",
        "Цель": "Угадать слово ведущего через ассоциации других игроков.",
        "Ход": "Ведущий загадывает слово и пишет его. Игроки по кругу называют ассоциации, а ведущий ловит «контакт» — совпадание смыслов.",
        "Важно": "Нельзя называть само слово и его однокоренные — иначе ход считается проигранным.",
    },
    "Пароль": {
        "icon": "🔤",
        "Цель": "Угадать слово, которое объясняет игрок.",
        "Ход": "Один игрок объясняет слово, остальные угадывают; угадавший становится следующим объясняющим.",
        "Важно": "Нельзя произносить само слово и однокоренные, а также использовать жесты.",
    },
}

RULE_TAG_META = {
    "Цель": ("🎯", "goal"),
    "Ход": ("🔄", "turn"),
    "Важно": ("⚠️", "important"),
    "Конец": ("🏁", "end"),
    "Очки": ("💬", "score"),
    "Победа": ("🏆", "win"),
}

def quick_rules_html(title, rules):
    """Собирает красивый блок правил с подсветками в стиле сайта."""
    if isinstance(rules, str):
        rules = {"Цель": rules}
    icon = str(rules.get("icon", "📖"))
    rows = []
    for label, text in rules.items():
        if label == "icon" or not text:
            continue
        emoji, tone = RULE_TAG_META.get(label, ("✦", "default"))
        safe_text = html.escape(str(text)).replace("\n", "<br>")
        rows.append(
            f'<div class="qr-row">'
            f'<span class="qr-tag qr-tag--{tone}">{emoji} {html.escape(label)}</span>'
            f'<span class="qr-text">{safe_text}</span>'
            f'</div>'
        )
    return (
        '<div class="rules-box">'
        '<div class="rules-label">📖 Краткие правила</div>'
        f'<div class="qr-title">{html.escape(icon)} {html.escape(str(title))}</div>'
        + "".join(rows)
        + '</div>'
    )

PINNED_FILE = Path(__file__).resolve().parent / "pinned_games.json"


def load_pinned_games() -> list[str]:
    """Загружает закреплённые игры из session_state или JSON-файла."""
    if "pinned_games" not in st.session_state:
        games: list[str] = []
        try:
            if PINNED_FILE.exists():
                data = json.loads(PINNED_FILE.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    games = [str(g).strip() for g in data if str(g).strip()]
        except (OSError, ValueError):
            games = []
        st.session_state.pinned_games = games
    return st.session_state.pinned_games


def save_pinned_games(games: list[str]) -> None:
    """Сохраняет закреплённые игры в session_state и JSON-файл."""
    clean: list[str] = []
    for game in games:
        name = str(game).strip()
        if name and name not in clean:
            clean.append(name)
    st.session_state.pinned_games = clean
    try:
        PINNED_FILE.write_text(
            json.dumps(clean, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    except OSError:
        st.warning("Не удалось записать закреплённые игры в файл — список сохранён только в этой сессии.")


def toggle_pin(game: str) -> None:
    """Добавляет или убирает игру в закреплённых."""
    pinned = load_pinned_games()
    if game in pinned:
        save_pinned_games([g for g in pinned if g != game])
        st.toast(f"«{game}» откреплена")
    else:
        save_pinned_games(pinned + [game])
        st.toast(f"«{game}» закреплена на главном экране")


def pin_toggle_button(game: str, key: str) -> None:
    """Кнопка-переключатель «Закрепить / Открепить» для любой сортировки."""
    pinned = load_pinned_games()
    label = "Открепить" if game in pinned else "📌 Закрепить"
    if st.button(label, key=key, use_container_width=True):
        toggle_pin(game)
        st.rerun()


def rules_for_game(game: str):
    """Находит краткие правила для игры по названию."""
    for key, data in QUICK_RULES.items():
        if key in str(game):
            return data
    return None


def open_quick_rules(game: str) -> None:
    """Открывает модалку с правилами или сообщает, что их ещё нет."""
    data = rules_for_game(game)
    if not data:
        st.toast("Правила пока не добавлены")
        return
    st.session_state["show_quick_rules"] = quick_rules_html(game, data)
    st.session_state["show_quick_rules_title"] = game


def render_quick_rules_modal() -> None:
    """Общее модальное окно кратких правил (доступно из любой вкладки)."""
    if not st.session_state.get("show_quick_rules"):
        return

    @st.dialog(st.session_state.get("show_quick_rules_title") or "Правила")
    def show_rules_modal():
        st.markdown(st.session_state.show_quick_rules, unsafe_allow_html=True)
        st.write("")
        if st.button("Понятно", use_container_width=True):
            st.session_state.show_quick_rules = None
            st.session_state.show_quick_rules_title = None
            st.rerun()

    show_rules_modal()


def player_options(players: list[dict]) -> list[str]:
    """Варианты игроков для выбора в форме партии."""
    return [f"{p['avatar']} {p['name']}" for p in players]


def avatar_for_player(name: str, players: list[dict]) -> str:
    """Находит аватар игрока по имени; если его нет — стандартный эмодзи."""
    target = str(name).strip()
    for p in players:
        if str(p.get("name", "")).strip() == target:
            return str(p.get("avatar", "")) or "🎲"
    return "🎲"


def achievement_badges(entries: list[dict]) -> list[dict]:
    """Простые ачивки по журналу партий."""
    from collections import Counter

    badges: list[dict] = []
    wins: Counter[str] = Counter()
    play_counts: Counter[str] = Counter()
    game_counts: Counter[str] = Counter()
    for e in entries:
        winner = str(e.get("winner", "")).strip()
        if winner and not winner.startswith("Команда:"):
            wins[winner] += 1
        game = str(e.get("game", "")).strip()
        if game:
            game_counts[game] += 1
        raw = e.get("participants") or []
        names = []
        if isinstance(raw, list):
            names = [str(n).strip() for n in raw if str(n).strip()]
        if names:
            for n in names:
                play_counts[n] += 1
        else:
            for n in [winner] if winner and not winner.startswith("Команда:") else []:
                play_counts[n] += 1
    if wins:
        name, count = wins.most_common(1)[0]
        if count >= 5:
            badges.append({"icon": "🏆", "title": "5 побед", "text": f"{name}: {count} побед"})
        if count >= 10:
            badges.append({"icon": "👑", "title": "10 побед", "text": f"{name}: {count} побед"})
    for name, count in play_counts.items():
        if count >= 10:
            badges.append({"icon": "🎖️", "title": "10 партий", "text": f"{name}: {count} партий"})
            break
    if game_counts:
        name, count = game_counts.most_common(1)[0]
        badges.append({"icon": "🎯", "title": "Самая частая игра", "text": f"{name}: {count} партий"})
    return badges

def games_journal_options() -> list[str]:
    base = list(COLLECTION_GAMES)
    custom = [str(e.get("game", "")).strip() for e in load_journal()]
    custom = [g for g in custom if g and g not in base]
    options = base + sorted(set(custom))
    return options + ["Другая игра (ввести вручную)"]


def journal_entry_date(entry: dict) -> date:
    """Приводит дату записи к ``date``; для битых значений возвращает минимум."""
    raw = str(entry.get("date", "") or "").strip()
    try:
        return datetime.strptime(raw, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return date.min

# ---------------------------------------------------------------------------
# СОСТОЯНИЕ СЕССИИ
# ---------------------------------------------------------------------------

DEFAULTS = {
    "r_health": 10,
    "r_morale": 5,
    "r_round": 1,
    "r_phase": 1,
    "ew_round": 1,
    "ew_phase": 1,
    "menu_choice": "Главная",
    "selected_game": None,
    "current_filter": "Все",
    "current_season": "Сезон 1",
}

for _key, _value in DEFAULTS.items():
    if _key not in st.session_state:
        st.session_state[_key] = _value

if st.session_state.menu_choice not in MENU:
    st.session_state.menu_choice = "Главная"
if st.session_state.current_season not in EPISODES:
    st.session_state.current_season = "Сезон 1"


# ---------------------------------------------------------------------------
# CALLBACKS
# ---------------------------------------------------------------------------

def go_to(menu_name: str) -> None:
    st.session_state.menu_choice = menu_name
    st.session_state.selected_game = None


def open_game(game_name: str) -> None:
    st.session_state.selected_game = game_name


def close_game() -> None:
    st.session_state.selected_game = None


def next_ew_phase() -> None:
    if st.session_state.ew_phase < 4:
        st.session_state.ew_phase += 1
    else:
        st.session_state.ew_phase = 1
        st.session_state.ew_round += 1


def next_r_phase() -> None:
    if st.session_state.r_phase < 6:
        st.session_state.r_phase += 1
    else:
        st.session_state.r_phase = 1
        st.session_state.r_round += 1


# ---------------------------------------------------------------------------
# HTML-ПОМОЩНИКИ
# ---------------------------------------------------------------------------

def page_hero(icon: str, title: str, subtitle: str, kicker: str) -> None:
    st.markdown(
        f"""
        <div class="page-hero">
            <div class="page-icon">{icon}</div>
            <div>
                <div class="page-kicker">{kicker}</div>
                <h1 class="page-title">{title}</h1>
                <p class="page-sub">{subtitle}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def progress_block(value: int, total: int, title: str, dots: bool = True) -> None:
    percent = max(0.0, min(100.0, value / total * 100))
    dot_html = ""
    if dots:
        items = []
        for index in range(1, total + 1):
            css = "active" if index == value else "done" if index < value else ""
            items.append(f'<span class="dot {css}"></span>')
        dot_html = f'<div class="progress-dots">{"".join(items)}</div>'

    st.markdown(
        f"""
        <div class="progress-card">
            <div class="progress-head">
                <span>{title}</span>
                <span><b>Фаза {value}</b> / {total}</span>
            </div>
            <div class="progress-track">
                <div class="progress-fill" style="width:{percent:.1f}%"></div>
            </div>
            {dot_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def game_icon(game_name: str) -> str:
    """Иконка игры: из кратких правил, справочника или по хэшу названия."""
    data = rules_for_game(game_name)
    if isinstance(data, dict) and data.get("icon"):
        return str(data["icon"])
    if game_name in GAME_ICONS:
        return GAME_ICONS[game_name]
    return FALLBACK_ICONS[sum(ord(ch) for ch in game_name) % len(FALLBACK_ICONS)]


def rules_for(game_name: str):
    if game_name in RULES:
        return RULES[game_name]
    for known_name, text in RULES.items():
        if game_name.startswith(known_name):
            return text
    return None


def slider_style(block_key: str, value: int, maximum: int, color: str, rgb: str) -> str:
    percent = value / maximum * 100 if maximum else 0
    return f"""
    <style>
        .st-key-{block_key} [data-testid="stSlider"] [role="group"] > div > div:first-child {{
            background: linear-gradient(to right,
                {color} 0%, {color} {percent:.1f}%,
                rgba(255,255,255,.10) {percent:.1f}%,
                rgba(255,255,255,.10) 100%) !important;
            box-shadow: 0 0 16px rgba({rgb}, .25) !important;
        }}
        .st-key-{block_key} [data-testid="stSlider"] [role="group"] > div > div:nth-child(2) {{
            background: {color} !important;
            border: 2px solid #0b0e14 !important;
            width: 22px !important;
            height: 22px !important;
            box-shadow: 0 0 0 4px rgba({rgb}, .18), 0 4px 14px rgba({rgb}, .55) !important;
        }}
    </style>
    """


CSS_TEMPLATE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap');

:root {
    --accent: __ACCENT__;
    --accent-2: __ACCENT2__;
    --accent-rgb: __RGB__;
    --on-accent: __ON_ACCENT__;
    --bg: __BG__;
    --bg-top: __BG_TOP__;
    --text: #e9ecf5;
    --muted: #97a0b5;
    --line: rgba(255,255,255,.08);
    --glass: rgba(255,255,255,.035);
}

html, body, .stApp, .stApp * {
    font-family: 'Montserrat', 'Segoe UI', system-ui, sans-serif !important;
}

header, header[data-testid="stHeader"] { display: none !important; height: 0 !important; }
[data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"],
#MainMenu, footer, [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] {
    display: none !important;
}

.stApp {
    color: var(--text);
    background:
        radial-gradient(1100px 620px at 8% -8%, rgba(var(--accent-rgb), .14), transparent 62%),
        radial-gradient(900px 520px at 105% 4%, rgba(80, 60, 140, .10), transparent 58%),
        radial-gradient(800px 520px at 50% 112%, rgba(var(--accent-rgb), .10), transparent 68%),
        linear-gradient(120deg, #090d14 0%, #141228 40%, #0c1020 70%, #080b11 100%);
    background-size: 140% 140%, 140% 140%, 140% 140%, 220% 220%;
    animation: appGradientShift 22s ease-in-out infinite;
}
@keyframes appGradientShift {
    0% { background-position: 0% 0%, 100% 0%, 50% 100%, 0% 50%; }
    50% { background-position: 20% 10%, 80% 10%, 40% 90%, 100% 50%; }
    100% { background-position: 0% 0%, 100% 0%, 50% 100%, 0% 50%; }
}

.block-container {
    padding-top: 1.1rem !important;
    padding-bottom: 4rem !important;
    max-width: 1180px !important;
}

h1, h2, h3, h4, h5, h6 { color: #fff !important; font-weight: 800 !important; letter-spacing: -.02em; }
a { color: var(--accent) !important; }
hr { border-color: var(--line) !important; }
.stMarkdown p { color: inherit; }

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: #0a0d13; }
::-webkit-scrollbar-thumb { background: #232a3a; border-radius: 999px; border: 2px solid #0a0d13; }
::-webkit-scrollbar-thumb:hover { background: var(--accent); }

.brandbar { display: flex; align-items: center; gap: .75rem; padding: .35rem 0 1rem; }
.brand-logo {
    width: 44px; height: 44px; border-radius: 14px; display: flex; align-items: center; justify-content: center;
    font-size: 22px; background: linear-gradient(135deg, rgba(var(--accent-rgb), .30), rgba(var(--accent-rgb), .06));
    border: 1px solid rgba(var(--accent-rgb), .35); box-shadow: 0 10px 26px -14px rgba(var(--accent-rgb), .9);
}
.brand-name { font-weight: 800; font-size: 1rem; color: #fff; line-height: 1.1; }
.brand-tag { font-size: .66rem; letter-spacing: .16em; text-transform: uppercase; color: var(--accent); font-weight: 600; margin-top: .2rem; }
.brand-spacer { flex: 1; }
.brand-pill { font-size: .68rem; padding: .32rem .65rem; border-radius: 999px; border: 1px solid var(--line); color: var(--muted); background: var(--glass); white-space: nowrap; }

div[data-testid="stButtonGroup"] { gap: .5rem !important; max-width: 100%; }
button[data-variant="pills"] {
    background: var(--glass) !important;
    border: 1px solid var(--line) !important;
    color: #aeb6c9 !important;
    border-radius: 999px !important;
    padding: .52rem 1rem !important;
    min-height: 0 !important;
    font-size: .84rem !important;
    font-weight: 600 !important;
    transition: transform .18s ease, background .18s ease, border-color .18s ease, color .18s ease, box-shadow .18s ease !important;
}
button[data-variant="pills"]:hover {
    background: rgba(var(--accent-rgb), .10) !important;
    border-color: rgba(var(--accent-rgb), .55) !important;
    color: #fff !important;
    transform: translateY(-1px);
}
button[data-variant="pills"][data-selected],
button[data-variant="pills"][data-selected]:hover,
button[data-testid="stBaseButton-pillsActive"],
button[data-testid="stBaseButton-pillsActive"]:hover {
    background: linear-gradient(135deg, var(--accent), var(--accent-2)) !important;
    border-color: transparent !important;
    color: var(--on-accent) !important;
    box-shadow: 0 8px 24px -6px rgba(var(--accent-rgb), .55) !important;
    transform: none;
}
button[data-variant="pills"][data-selected] *,
button[data-testid="stBaseButton-pillsActive"] * { color: var(--on-accent) !important; }

.stButton > button, .stDownloadButton > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: .86rem !important;
    transition: transform .18s ease, box-shadow .18s ease, background .18s ease, border-color .18s ease, filter .18s ease !important;
}
button[data-testid="stBaseButton-secondary"] {
    background: var(--glass) !important;
    border: 1px solid var(--line) !important;
    color: #dfe3ee !important;
}
button[data-testid="stBaseButton-secondary"]:hover {
    background: rgba(var(--accent-rgb), .08) !important;
    border-color: rgba(var(--accent-rgb), .55) !important;
    color: #fff !important;
    transform: translateY(-1px);
    box-shadow: 0 10px 24px -14px rgba(var(--accent-rgb), .8);
}
button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, var(--accent), var(--accent-2)) !important;
    border: none !important;
    color: var(--on-accent) !important;
    box-shadow: 0 10px 26px -8px rgba(var(--accent-rgb), .65) !important;
}
button[data-testid="stBaseButton-primary"]:hover {
    filter: brightness(1.08);
    transform: translateY(-1px);
    box-shadow: 0 14px 34px -8px rgba(var(--accent-rgb), .85) !important;
}
button[data-testid="stBaseButton-primary"] * { color: var(--on-accent) !important; }
button:focus-visible { outline: 2px solid var(--accent) !important; outline-offset: 2px; }

[data-baseweb="input"], [data-baseweb="select"] > div, [data-baseweb="base-input"] {
    background: rgba(255,255,255,.04) !important;
    border-color: var(--line) !important;
    border-radius: 12px !important;
    color: var(--text) !important;
}
[data-baseweb="input"]:focus-within, [data-baseweb="select"] > div:focus-within {
    border-color: rgba(var(--accent-rgb), .7) !important;
    box-shadow: 0 0 0 3px rgba(var(--accent-rgb), .14) !important;
}
[data-baseweb="input"] input, [data-baseweb="select"] div, [data-baseweb="select"] span { color: var(--text) !important; }
[data-testid="stNumberInput"] input { color: #fff !important; font-weight: 700 !important; }
[data-testid="stNumberInput"] button { background: transparent !important; border: none !important; color: var(--accent) !important; }
[data-testid="stWidgetLabel"] p { color: #b9c0d1 !important; font-size: .78rem !important; font-weight: 600 !important; }
[data-baseweb="popover"] [data-baseweb="menu"] { background: #121722 !important; border: 1px solid var(--line) !important; }
[data-baseweb="popover"] li { color: var(--text) !important; }

.hero { padding: .8rem 0 1.6rem; }
.hero-badge {
    display: inline-flex; align-items: center; gap: .45rem; padding: .38rem .8rem; border-radius: 999px;
    background: rgba(var(--accent-rgb), .08); border: 1px solid rgba(var(--accent-rgb), .32);
    color: var(--accent); font-size: .68rem; font-weight: 700; letter-spacing: .16em; text-transform: uppercase;
}
h1.hero-title { font-size: clamp(2rem, 5.2vw, 3.5rem) !important; line-height: 1.04; margin: .9rem 0 .6rem; }
.hero-title span { color: var(--accent); text-shadow: 0 0 40px rgba(var(--accent-rgb), .35); }
.hero-sub { color: var(--muted); font-size: clamp(.9rem, 1.6vw, 1.05rem); line-height: 1.65; max-width: 44rem; margin: 0; }

.page-hero { display: flex; align-items: center; gap: 1rem; padding: .9rem 0 1.2rem; }
.page-icon {
    width: 66px; height: 66px; flex: 0 0 66px; border-radius: 20px; display: flex; align-items: center; justify-content: center;
    font-size: 32px; background: linear-gradient(140deg, rgba(var(--accent-rgb), .30), rgba(var(--accent-rgb), .05));
    border: 1px solid rgba(var(--accent-rgb), .35); box-shadow: 0 16px 36px -20px rgba(var(--accent-rgb), 1);
}
.page-kicker { font-size: .66rem; letter-spacing: .2em; text-transform: uppercase; color: var(--accent); font-weight: 700; margin-bottom: .22rem; }
h1.page-title { font-size: clamp(1.55rem, 3.6vw, 2.3rem) !important; margin: 0 !important; line-height: 1.08; }
.page-sub { color: var(--muted); margin: .35rem 0 0; font-size: .88rem; line-height: 1.5; }

.section-title { font-size: 1.05rem; font-weight: 800; color: #fff; margin: 1.1rem 0 .15rem; }
.section-sub { color: var(--muted); font-size: .8rem; margin: 0 0 .8rem; }
.section-head { display: flex; align-items: baseline; justify-content: space-between; gap: 1rem; margin: 1.2rem 0 .7rem; }
.section-head .section-title { margin: 0; }

.stat-row { display: flex; gap: .7rem; flex-wrap: wrap; margin: .2rem 0 .9rem; }
.stat-card:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,0.34); }
.stat-card {
    flex: 1 1 140px; position: relative; overflow: hidden; border-radius: 16px; padding: .8rem 1rem;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.10);
    box-shadow: 0 4px 15px rgba(0,0,0,0.28);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.stat-card::after {
    content: ""; position: absolute; right: -30px; bottom: -40px; width: 100px; height: 100px;
    background: radial-gradient(circle, rgba(var(--accent-rgb), .22), transparent 70%);
}
.stat-label { display: block; font-size: .64rem; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); font-weight: 700; }
.stat-value { display: block; font-size: 1.5rem; font-weight: 800; color: #fff; line-height: 1.25; margin-top: .15rem; }
.stat-value small { font-size: .9rem; color: var(--muted); font-weight: 600; }

.progress-card {
    background: linear-gradient(150deg, rgba(255,255,255,.055), rgba(255,255,255,.015));
    border: 1px solid var(--line); border-radius: 18px; padding: .95rem 1.1rem; margin: .15rem 0 1rem;
}
.progress-head {
    display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; margin-bottom: .6rem;
    font-size: .72rem; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); font-weight: 700;
}
.progress-head b { color: #fff; font-size: .9rem; }
.progress-track { height: 10px; border-radius: 999px; background: rgba(255,255,255,.075); overflow: hidden; box-shadow: inset 0 1px 2px rgba(0,0,0,.4); }
.progress-fill {
    height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--accent-2), var(--accent));
    box-shadow: 0 0 18px rgba(var(--accent-rgb), .55); transition: width .45s cubic-bezier(.2,.7,.2,1);
}
.progress-dots { display: flex; gap: .35rem; margin-top: .65rem; }
.dot { flex: 1 1 0; height: 4px; border-radius: 999px; background: rgba(255,255,255,.08); }
.dot.done { background: var(--accent); opacity: .5; }
.dot.active { background: var(--accent); box-shadow: 0 0 10px rgba(var(--accent-rgb), .8); }

.phase-box {
    display: flex; gap: 1rem; align-items: flex-start; padding: 1.1rem 1.2rem; margin-bottom: 1rem;
    border-radius: 18px; background: linear-gradient(135deg, rgba(var(--accent-rgb), .12), rgba(255,255,255,.02));
    border: 1px solid rgba(var(--accent-rgb), .22); backdrop-filter: blur(16px);
}
.phase-emoji {
    width: 52px; height: 52px; flex: 0 0 52px; border-radius: 15px; display: flex; align-items: center; justify-content: center;
    font-size: 26px; background: rgba(var(--accent-rgb), .12); border: 1px solid rgba(var(--accent-rgb), .28);
}
.phase-title { color: #fff; font-weight: 800; font-size: 1rem; margin-bottom: .25rem; }
.phase-text { color: #aeb6c9; font-size: .86rem; line-height: 1.6; }

.phase-hero {
    text-align: center; padding: 1.5rem 1rem 1.4rem; border-radius: 22px; margin-bottom: 1rem;
    border: 1px solid rgba(var(--accent-rgb), .22);
    background:
        radial-gradient(circle at 50% -20%, rgba(var(--accent-rgb), .22), transparent 65%),
        linear-gradient(160deg, rgba(255,255,255,.045), rgba(255,255,255,.012));
}
.phase-hero-icon { font-size: 44px; line-height: 1; filter: drop-shadow(0 8px 20px rgba(var(--accent-rgb), .4)); }
.phase-hero-num { margin-top: .5rem; font-size: .66rem; letter-spacing: .24em; text-transform: uppercase; color: var(--accent); font-weight: 800; }
.phase-hero-title { font-size: clamp(1.6rem, 4.4vw, 2.4rem); font-weight: 800; color: #fff; margin: .25rem 0 .45rem; line-height: 1.1; }
.phase-hero-text { color: #aeb6c9; font-size: .9rem; line-height: 1.65; max-width: 38rem; margin: 0 auto; }

[class*="st-key-home_card_"] {
    --card-accent: var(--accent); --card-rgb: var(--accent-rgb);
    position: relative; overflow: hidden; min-height: 315px; padding: 1.35rem 1.35rem 1.15rem !important;
    border-radius: 24px; border: 1px solid rgba(255,255,255,.085);
    background: linear-gradient(160deg, rgba(255,255,255,.055), rgba(255,255,255,.012));
    backdrop-filter: blur(18px); box-shadow: 0 24px 50px -34px #000;
    transition: transform .25s ease, border-color .25s ease, box-shadow .25s ease;
    display: flex; flex-direction: column;
}
[class*="st-key-home_card_"]::before {
    content: ""; position: absolute; top: -90px; right: -80px; width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(var(--card-rgb), .22), transparent 68%); pointer-events: none;
}
[class*="st-key-home_card_"]:hover {
    transform: translateY(-6px); border-color: rgba(var(--card-rgb), .55);
    box-shadow: 0 30px 60px -30px rgba(var(--card-rgb), .55);
}
[class*="st-key-home_card_"] [data-testid="stVerticalBlock"] { gap: .45rem; flex: 1 1 auto; }
[class*="st-key-home_card_"] .stButton { margin-top: auto; }
.st-key-home_card_ew { --card-accent: #8ecae6; --card-rgb: 142,202,230; }
.st-key-home_card_rc { --card-accent: #d4a373; --card-rgb: 212,163,115; }
.st-key-home_card_tt { --card-accent: #ffb703; --card-rgb: 255,183,3; }
.card-icon-wrap {
    width: 64px; height: 64px; border-radius: 18px; display: flex; align-items: center; justify-content: center;
    font-size: 31px; background: linear-gradient(140deg, rgba(var(--card-rgb), .28), rgba(var(--card-rgb), .05));
    border: 1px solid rgba(var(--card-rgb), .38); box-shadow: 0 12px 28px -18px rgba(var(--card-rgb), 1); margin-bottom: .9rem;
}
.card-title { font-size: 1.18rem; font-weight: 800; color: #fff; line-height: 1.2; margin-bottom: .35rem; }
.card-desc { font-size: .82rem; line-height: 1.55; color: #9fa8bc; margin-bottom: .75rem; flex: 1 1 auto; }
.card-tags { display: flex; gap: .4rem; flex-wrap: wrap; margin-bottom: .9rem; }
.card-tags span {
    font-size: .64rem; letter-spacing: .06em; text-transform: uppercase; font-weight: 700; color: var(--card-accent);
    background: rgba(var(--card-rgb), .09); border: 1px solid rgba(var(--card-rgb), .22); padding: .28rem .55rem; border-radius: 999px;
}

[class*="st-key-ew_player_"] {
    background: linear-gradient(160deg, rgba(255,255,255,.05), rgba(255,255,255,.012));
    border: 1px solid var(--line); border-radius: 20px; padding: 1rem !important; height: 100%; backdrop-filter: blur(16px);
}
.player-head {
    display: flex; align-items: center; gap: .5rem; font-size: .78rem; letter-spacing: .12em;
    text-transform: uppercase; font-weight: 800; color: #fff; margin: .1rem 0 .55rem;
}
.player-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 12px rgba(var(--accent-rgb), .9); }

[class*="st-key-ew_res_"] {
    background: rgba(255,255,255,.032); border: 1px solid var(--line); border-radius: 14px;
    padding: .6rem .5rem .35rem !important; text-align: center; height: 100%;
}
[class*="st-key-ew_res_"] [data-testid="stVerticalBlock"] { gap: .15rem; }
.res-ico { font-size: 1.15rem; line-height: 1.1; }
.res-name { font-size: .6rem; letter-spacing: .1em; text-transform: uppercase; font-weight: 700; color: var(--muted); margin: .1rem 0 .3rem; }
[class*="st-key-ew_res_"] [data-testid="stNumberInput"] { min-width: 0; }
[class*="st-key-ew_res_"] [data-baseweb="input"] { border-radius: 10px !important; }
[class*="st-key-ew_res_"] [data-testid="stNumberInput"] input {
    text-align: center; font-size: .9rem !important; padding-left: .1rem !important; padding-right: .1rem !important;
}
[class*="st-key-ew_res_"] [data-testid="stNumberInput"] button { display: none; }

.st-key-health_card, .st-key-morale_card {
    background: linear-gradient(160deg, rgba(255,255,255,.05), rgba(255,255,255,.012));
    border: 1px solid var(--line); border-radius: 20px; padding: 1rem 1.1rem .5rem !important; height: 100%;
}
.slider-head { display: flex; align-items: center; gap: .7rem; margin-bottom: .35rem; }
.slider-ico {
    width: 42px; height: 42px; border-radius: 12px; display: flex; align-items: center; justify-content: center;
    font-size: 20px; background: rgba(255,255,255,.05); border: 1px solid var(--line);
}
.slider-name { font-size: .9rem; font-weight: 800; color: #fff; }
.slider-hint { font-size: .7rem; color: var(--muted); margin-top: .1rem; }
.st-key-health_card [data-testid="stSliderThumbValue"] { color: #ef476f !important; font-weight: 800 !important; }
.st-key-morale_card [data-testid="stSliderThumbValue"] { color: #4cc9f0 !important; font-weight: 800 !important; }
[data-testid="stSlider"] [role="group"] > div > div:first-child { border-radius: 999px !important; height: 8px !important; }

[class*="st-key-tt_card_"] {
    background: linear-gradient(160deg, rgba(255,255,255,.045), rgba(255,255,255,.012));
    border: 1px solid var(--line); border-radius: 18px; padding: .9rem 1rem .8rem !important; height: 100%;
    transition: transform .2s ease, border-color .2s ease, background .2s ease;
}
[class*="st-key-tt_card_"]:hover {
    transform: translateY(-3px); border-color: rgba(var(--accent-rgb), .5);
    background: linear-gradient(160deg, rgba(var(--accent-rgb), .09), rgba(255,255,255,.012));
}
[class*="st-key-tt_card_"] [data-testid="stVerticalBlock"] { gap: .45rem; }
.game-card:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,0.34); }
.game-card {
    display: block;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 18px;
    padding: .9rem 1rem;
    color: inherit;
    text-decoration: none;
    transition: transform .25s ease, box-shadow .25s ease;
    margin-bottom: .7rem;
    box-sizing: border-box;
    position: relative;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(0,0,0,0.28);
}
.game-card-head { display: flex; align-items: center; gap: .7rem; min-height: 42px; }
.game-card-ico {
    width: 42px; height: 42px; flex: 0 0 42px; border-radius: 12px; display: flex; align-items: center; justify-content: center;
    font-size: 20px; background: rgba(var(--accent-rgb), .12); border: 1px solid rgba(var(--accent-rgb), .24);
}
.game-card-name { font-size: .9rem; font-weight: 700; color: #fff; line-height: 1.3; }

.rules-box {
    background: linear-gradient(160deg, rgba(255,255,255,.05), rgba(255,255,255,.015));
    border: 1px solid rgba(var(--accent-rgb), .22); border-radius: 22px; padding: 1.3rem 1.4rem;
    backdrop-filter: blur(18px); box-shadow: 0 24px 60px -40px #000;
}
.rules-label {
    display: flex; align-items: center; gap: .45rem; font-size: .66rem; letter-spacing: .2em;
    text-transform: uppercase; font-weight: 800; color: var(--accent); margin-bottom: .7rem;
}
.rules-text { color: #d6dbe7; font-size: .95rem; line-height: 1.75; margin: 0; }
.rules-empty .rules-text { color: var(--muted); }

/* Краткие правила в коллекции — те же подсветки, что и на остальном сайте */
.qr-title { color: #fff; font-weight: 800; font-size: 1.08rem; margin: .25rem 0 .95rem; line-height: 1.3; }
.qr-row { display: flex; gap: .75rem; align-items: flex-start; margin-bottom: .8rem; }
.qr-row:last-child { margin-bottom: 0; }
.qr-tag {
    flex: 0 0 auto; min-width: 88px; text-align: center;
    font-size: .68rem; font-weight: 800; letter-spacing: .09em; text-transform: uppercase;
    padding: .34rem .6rem; border-radius: 999px; white-space: nowrap;
    border: 1px solid rgba(var(--accent-rgb), .35); background: rgba(var(--accent-rgb), .12); color: var(--accent);
}
.qr-tag--goal { color: #8ff0a8; border-color: rgba(143,240,168,.38); background: rgba(143,240,168,.10); }
.qr-tag--turn { color: var(--accent-2); border-color: rgba(var(--accent-rgb), .42); background: rgba(var(--accent-rgb), .13); }
.qr-tag--important { color: #ffb703; border-color: rgba(255,183,3,.40); background: rgba(255,183,3,.10); }
.qr-tag--end, .qr-tag--score, .qr-tag--win {
    color: #c77dff; border-color: rgba(199,125,255,.36); background: rgba(199,125,255,.10);
}
.qr-text { color: #d6dbe7; font-size: .92rem; line-height: 1.7; padding-top: .12rem; }

.tip {
    display: flex; gap: .6rem; align-items: flex-start; padding: .8rem .95rem; border-radius: 14px;
    background: rgba(var(--accent-rgb), .06); border: 1px solid rgba(var(--accent-rgb), .18);
    color: #b8c0d2; font-size: .78rem; line-height: 1.55; margin-top: 1rem;
}
.footnote { text-align: center; color: #596174; font-size: .65rem; letter-spacing: .12em; text-transform: uppercase; margin-top: 2rem; }

.journal-entry {
    background: var(--glass);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 12px 14px;
    margin-bottom: 10px;
}
.journal-entry-head { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; }
.journal-entry-game { color: var(--text); font-weight: 800; font-size: 1.05rem; }
.journal-entry-date { color: var(--muted); font-size: .8rem; white-space: nowrap; }
.journal-entry-meta { display: flex; flex-wrap: wrap; gap: 14px; color: var(--muted); font-size: .82rem; margin-top: 6px; }
.journal-entry-notes { color: var(--text); opacity: .82; font-size: .86rem; margin-top: 8px; white-space: pre-wrap; }
.journal-entry-actions { display: flex; gap: .45rem; margin-top: 10px; flex-wrap: wrap; }
[class*="st-key-journal_chart_box"] {
    background: var(--glass); border: 1px solid var(--line); border-radius: 14px;
    padding: 12px 14px; margin: 12px 0 0;
}
.journal-chart-title {
    color: var(--accent); font-size: .66rem; letter-spacing: .2em;
    text-transform: uppercase; font-weight: 800; margin-bottom: .4rem;
}
.journal-top3 { margin-top: 12px; }
.journal-top3-row {
    display: flex; align-items: baseline; justify-content: space-between; gap: 10px;
    padding: 5px 0; border-top: 1px solid rgba(255,255,255,.06);
    color: var(--text); font-size: .85rem;
}
.journal-top3-row:first-of-type { border-top: 0; }
.journal-top3-row b { color: var(--accent2); }
.journal-edit {
    background: rgba(var(--accent-rgb), .07); border: 1px solid rgba(var(--accent-rgb), .28);
    border-radius: 14px; padding: 14px; margin-bottom: 12px;
}
.journal-achievements { margin-top: 12px; }
.journal-achievement-row {
    display: flex; align-items: center; gap: 10px;
    padding: 7px 0; border-top: 1px solid rgba(255,255,255,.06);
    color: var(--text); font-size: .85rem;
}
.journal-achievement-row:first-of-type { border-top: 0; }
.journal-achievement-row b { color: var(--accent2); }
.player-card {
    background: var(--glass); border: 1px solid var(--line); border-radius: 14px;
    padding: 12px 14px; margin-bottom: 10px;
}
.player-card-head { display: flex; align-items: center; gap: 10px; }
.player-avatar { font-size: 1.5rem; line-height: 1; }
.player-name { color: var(--text); font-weight: 800; font-size: 1.05rem; }
.player-stats { color: var(--muted); font-size: .82rem; margin-top: 6px; }

@media (max-width: 640px) {
    .block-container { padding-left: .85rem !important; padding-right: .85rem !important; padding-top: .8rem !important; }
    [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; }
    [data-testid="stColumn"] { flex: 1 1 100% !important; width: 100% !important; min-width: 100% !important; }
    .hero { padding-top: .4rem; }
    .hero-title { margin-top: .7rem; }
    [class*="st-key-home_card_"] { min-height: 0; }
    .stat-row { gap: .5rem; }
    .stat-card { flex: 1 1 calc(50% - .5rem); padding: .7rem .8rem; }
    .stat-value { font-size: 1.3rem; }
    button[data-variant="pills"] { padding: .46rem .8rem !important; font-size: .78rem !important; }
    div[data-testid="stButtonGroup"] { max-width: 100%; }
    .phase-hero { padding: 1.2rem .9rem; }
    .page-icon { width: 54px; height: 54px; flex-basis: 54px; border-radius: 16px; font-size: 26px; }
    .page-hero { gap: .75rem; }
    .phase-box { padding: .95rem; gap: .75rem; }
    .phase-emoji { width: 44px; height: 44px; flex-basis: 44px; font-size: 22px; border-radius: 13px; }
    [class*="st-key-ew_player_"] [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; gap: .3rem !important; }
    [class*="st-key-ew_player_"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        flex: 1 1 0 !important; width: auto !important; min-width: 0 !important;
    }
    [class*="st-key-ew_res_"] { padding: .45rem .25rem .25rem !important; }
    [class*="st-key-ew_res_"] [data-testid="stNumberInput"] { min-width: 0 !important; width: 100% !important; }
    [class*="st-key-ew_res_"] input { padding: 0 !important; }
}

@media (max-width: 380px) {
    .block-container { padding-left: .7rem !important; padding-right: .7rem !important; }
    .brand-name { font-size: .9rem; }
    .brand-pill { display: none; }
}


</style>
"""

def inject_css(theme: dict) -> None:
    css = CSS_TEMPLATE
    replacements = {
        "__ACCENT__": theme["accent"],
        "__ACCENT2__": theme["accent2"],
        "__RGB__": theme["rgb"],
        "__ON_ACCENT__": theme["on_accent"],
        "__BG__": theme["bg"],
        "__BG_TOP__": theme["bg_top"],
    }
    for token, value in replacements.items():
        css = css.replace(token, value)
    st.markdown(css, unsafe_allow_html=True)


menu = st.session_state.menu_choice
inject_css(THEMES[menu])

st.markdown(
    f"""
    <div class="brandbar">
        <div class="brand-logo">🎲</div>
        <div>
            <div class="brand-name">Игровой Компаньон</div>
            <div class="brand-tag">настольный помощник</div>
        </div>
        <div class="brand-spacer"></div>
        <div class="brand-pill">{NAV_ICONS[menu]} {menu}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

nav_value = st.pills(
    "Навигация",
    MENU,
    selection_mode="single",
    required=True,
    format_func=lambda item: f"{NAV_ICONS[item]} {item}",
    key="menu_choice",
    label_visibility="collapsed",
    width="stretch",
)
if isinstance(nav_value, list):
    nav_value = nav_value[0] if nav_value else None
menu = nav_value or st.session_state.menu_choice

if menu != "Тейбл Тайм":
    st.session_state.selected_game = None

# ---------------------------------------------------------------------------
# ГЛАВНАЯ
# ---------------------------------------------------------------------------

if menu == "Главная":
    st.markdown(
        """
        <div class="hero">
            <div class="hero-badge">🎲 Настольные игры · Компаньон</div>
            <h1 class="hero-title">Игровой <span>Компаньон</span></h1>
            <p class="hero-sub">Один помощник для всей игровой полки: следи за ресурсами, фазами и раундами,
            открывай правила любимых мини-игр и не теряй темп вечера.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="section-head">
            <div>
                <div class="section-title">Выбери игру</div>
                <div class="section-sub">Три режима для одной отличной вечеринки</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    home_cols = st.columns(3, gap="medium")
    for column, game in zip(home_cols, HOME_GAMES):
        with column:
            with st.container(key=f"home_card_{game['key']}"):
                tags = "".join(f"<span>{tag}</span>" for tag in game["tags"])
                st.markdown(
                    f"""
                    <div class="card-icon-wrap">{game['icon']}</div>
                    <div class="card-title">{game['title']}</div>
                    <div class="card-desc">{game['desc']}</div>
                    <div class="card-tags">{tags}</div>
                    """,
                    unsafe_allow_html=True,
                )
                st.button(
                    "Открыть  →",
                    key=f"home_open_{game['key']}",
                    on_click=go_to,
                    args=(game["menu"],),
                    width="stretch",
                )

    st.markdown(
        """
        <div class="tip">
            <span>💡</span>
            <span>Совет: начни с «Тейбл Тайм», чтобы выбрать серию на вечер, а трекеры открой,
            когда партия уже на столе.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- ЗАКРЕПЛЁННЫЕ ИГРЫ ---
    st.markdown(
        """
        <div class="section-head">
            <div>
                <div class="section-title">📌 Закреплённые игры</div>
                <div class="section-sub">Любимые игры всегда под рукой</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    pinned_games = load_pinned_games()
    if not pinned_games:
        st.markdown(
            """
            <div class="note-card">
                <div class="note-title">Здесь пока пусто</div>
                <div class="note-text">Закрепи игры из коллекции, чтобы они были под рукой</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        for i, pinned_game in enumerate(pinned_games):
            icon = html.escape(game_icon(pinned_game))
            name = html.escape(pinned_game)
            has_rules = rules_for_game(pinned_game) is not None
            with st.container(key=f"pinned_card_{i}"):
                st.markdown(
                    f"""
                    <div class="game-card">
                        <div class="game-card-head">
                            <div class="game-card-ico">{icon}</div>
                            <div class="game-card-name">{name}</div>
                        </div>
                        <div class="game-card-meta">{"Правила доступны" if has_rules else "Без правил"}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                rules_col, unpin_col = st.columns([1.4, 1], gap="small")
                with rules_col:
                    if st.button("📖 Открыть правила", key=f"pinned_rules_{i}", use_container_width=True):
                        open_quick_rules(pinned_game)
                with unpin_col:
                    if st.button("Открепить", key=f"pinned_unpin_{i}", use_container_width=True):
                        save_pinned_games([g for g in pinned_games if g != pinned_game])
                        st.toast(f"«{pinned_game}» откреплена")
                        st.rerun()
        st.write("")

    st.markdown(
        """
        <div class="note-card" style="margin-top:18px;">
            <div class="note-title">🎲 Хочешь сыграть в детектива?</div>
            <div class="note-text">Попробуй нашу социальную игру <b>«Зачарованные»</b> — скрытые роли, QR-коды и расследования.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.link_button("🕵️ Открыть Зачарованных", "https://hantise-test.streamlit.app/", use_container_width=True)

# ---------------------------------------------------------------------------
# ВЕЧНАЯ ЗИМА
# ---------------------------------------------------------------------------

elif menu == "Вечная зима":
    phase = st.session_state.ew_phase
    round_no = st.session_state.ew_round
    phase_icon, phase_title, phase_text = EW_PHASES[phase]

    page_hero(
        "🏔️",
        "Вечная зима",
        "Палеоиндейцы · ресурсы, фазы и раунды",
        "Режим племени",
    )

    st.markdown(
        f"""
        <div class="stat-row">
            <div class="stat-card">
                <span class="stat-label">Раунд</span>
                <span class="stat-value">{round_no}</span>
            </div>
            <div class="stat-card">
                <span class="stat-label">Текущая фаза</span>
                <span class="stat-value">{phase}<small> / 4</small></span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    progress_block(phase, 4, "Прогресс раунда")

    st.markdown(
        f"""
        <div class="phase-box">
            <div class="phase-emoji">{phase_icon}</div>
            <div>
                <div class="phase-title">{phase_title}</div>
                <div class="phase-text">{phase_text}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.button(
        "Следующая фаза  →",
        key="ew_next_phase",
        on_click=next_ew_phase,
        type="primary",
        width="stretch",
    )

    st.markdown(
        """
        <div class="section-title">Игроки и ресурсы</div>
        <div class="section-sub">Отмечайте запасы каждого племени после фазы добычи</div>
        """,
        unsafe_allow_html=True,
    )

    num_players = st.number_input(
        "Сколько игроков?",
        min_value=1,
        max_value=4,
        value=2,
        step=1,
        key="ew_num_players",
    )

    resources = [
        ("food", "🍖", "Еда", 5),
        ("tools", "🛠️", "Орудия", 3),
        ("labor", "💪", "Труд", 4),
    ]

    player_columns = st.columns(min(num_players, 2), gap="medium")
    for player_index in range(num_players):
        with player_columns[player_index % len(player_columns)]:
            with st.container(key=f"ew_player_{player_index}"):
                st.markdown(
                    f'<div class="player-head"><span class="player-dot"></span>Игрок {player_index + 1}</div>',
                    unsafe_allow_html=True,
                )
                st.selectbox(
                    "Племя",
                    TRIBES,
                    key=f"ew_tribe_{player_index}",
                )

                resource_columns = st.columns(3, gap="small")
                for resource_column, (slug, icon, label, default_value) in zip(resource_columns, resources):
                    with resource_column:
                        with st.container(key=f"ew_res_{slug}_{player_index}"):
                            st.markdown(
                                f'<div class="res-ico">{icon}</div><div class="res-name">{label}</div>',
                                unsafe_allow_html=True,
                            )
                            st.number_input(
                                label,
                                min_value=0,
                                max_value=50,
                                value=default_value,
                                key=f"ew_{slug}_{player_index}",
                                label_visibility="collapsed",
                            )

# ---------------------------------------------------------------------------
# РОБИНЗОН КРУЗО
# ---------------------------------------------------------------------------

elif menu == "Робинзон Крузо":
    phase = st.session_state.r_phase
    round_no = st.session_state.r_round
    phase_icon, phase_title, phase_text = R_PHASES[phase]

    page_hero(
        "🏝️",
        "Робинзон Крузо",
        "Выживание на необитаемом острове · шесть фаз дня",
        "Дневник выжившего",
    )

    st.markdown(
        f"""
        <div class="stat-row">
            <div class="stat-card">
                <span class="stat-label">Раунд</span>
                <span class="stat-value">{round_no}</span>
            </div>
            <div class="stat-card">
                <span class="stat-label">Фаза дня</span>
                <span class="stat-value">{phase}<small> / 6</small></span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    progress_block(phase, 6, "Прогресс фаз")

    st.markdown(
        f"""
        <div class="phase-hero">
            <div class="phase-hero-icon">{phase_icon}</div>
            <div class="phase-hero-num">Фаза {phase} из 6</div>
            <div class="phase-hero-title">{phase_title}</div>
            <p class="phase-hero-text">{phase_text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.button(
        "Выполнить фазу и перейти к следующей  →",
        key="r_next_phase",
        on_click=next_r_phase,
        type="primary",
        width="stretch",
    )

    st.markdown(
        """
        <div class="section-title">Состояние лагеря</div>
        <div class="section-sub">Следи за силами команды — от них зависит исход партии</div>
        """,
        unsafe_allow_html=True,
    )

    state_columns = st.columns(2, gap="medium")

    with state_columns[0]:
        with st.container(key="health_card"):
            st.markdown(
                """
                <div class="slider-head">
                    <div class="slider-ico">❤️</div>
                    <div>
                        <div class="slider-name">Здоровье</div>
                        <div class="slider-hint">0 — критично · 20 — отлично</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            health_value = st.slider(
                "Здоровье",
                min_value=0,
                max_value=20,
                value=st.session_state.r_health,
                label_visibility="collapsed",
            )
            st.session_state.r_health = health_value
            st.markdown(
                slider_style("health_card", health_value, 20, "#ef476f", "239,71,111"),
                unsafe_allow_html=True,
            )

    with state_columns[1]:
        with st.container(key="morale_card"):
            st.markdown(
                """
                <div class="slider-head">
                    <div class="slider-ico">🌤️</div>
                    <div>
                        <div class="slider-name">Мораль</div>
                        <div class="slider-hint">0 — паника · 10 — боевой дух</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            morale_value = st.slider(
                "Мораль",
                min_value=0,
                max_value=10,
                value=st.session_state.r_morale,
                label_visibility="collapsed",
            )
            st.session_state.r_morale = morale_value
            st.markdown(
                slider_style("morale_card", morale_value, 10, "#4cc9f0", "76,201,240"),
                unsafe_allow_html=True,
            )

    st.markdown(
        """
        <div class="tip">
            <span>🧭</span>
            <span>Не забывай про ночь: если еды не хватило, здоровье падает, а низкая мораль
            усложняет действия всего лагеря.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# ТЕЙБЛ ТАЙМ
# ---------------------------------------------------------------------------

elif menu == "Тейбл Тайм":
    selected_game = st.session_state.selected_game

    if selected_game:
        game_season = next(
            (season_name for season_name, games in EPISODES.items() if selected_game in games),
            "Сезон 1",
        )
        game_number = EPISODES[game_season].index(selected_game) + 1

        st.button(
            "← Назад к сериям",
            key="tt_back",
            on_click=close_game,
        )

        page_hero(
            game_icon(selected_game),
            selected_game,
            f"{game_season} · Серия {game_number}",
            "Правила серии",
        )

        rules_text = rules_for(selected_game)
        if rules_text:
            st.markdown(
                f"""
                <div class="rules-box">
                    <div class="rules-label">📖 Правила</div>
                    <p class="rules-text">{rules_text}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div class="rules-box rules-empty">
                    <div class="rules-label">📖 Правила</div>
                    <p class="rules-text">Правила этой серии пока не добавлены — скоро здесь появится
                    подробный гайд. А пока можно смело импровизировать!</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    else:
        page_hero(
            "🎲",
            "Тейбл Тайм",
            "Сезоны, серии и правила мини-игр",
            "Игровой вечер",
        )

        st.markdown(
            """
            <div class="section-title">Сезон</div>
            <div class="section-sub">Выбери сезон — и переходи к списку серий</div>
            """,
            unsafe_allow_html=True,
        )

        seasons = list(EPISODES.keys())
        season = st.pills(
            "Сезон",
            seasons,
            selection_mode="single",
            required=True,
            default=st.session_state.current_season,
            format_func=lambda item: f"🎬 {item}",
            key="current_season",
            label_visibility="collapsed",
        )
        if isinstance(season, list):
            season = season[0] if season else None
        season = season or st.session_state.current_season
        season_index = seasons.index(season)

        st.markdown(
            f"""
            <div class="section-head">
                <div>
                    <div class="section-title">Серии · {season}</div>
                    <div class="section-sub">{len(EPISODES[season])} игр в сезоне</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        episode_columns = st.columns(2, gap="medium")
        for episode_index, episode in enumerate(EPISODES[season]):
            with episode_columns[episode_index % len(episode_columns)]:
                with st.container(key=f"tt_card_{season_index}_{episode_index}"):
                    st.markdown(
                        f"""
                        <div class="game-card-head">
                            <div class="game-card-ico">{game_icon(episode)}</div>
                            <div class="game-card-name">{episode}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.button(
                        "Подробнее",
                        key=f"tt_open_{season_index}_{episode_index}",
                        on_click=open_game,
                        args=(episode,),
                        width="stretch",
                    )

        st.button(
            "🎲 Случайная серия",
            key="tt_random_episode",
            on_click=open_game,
            args=(random.choice(EPISODES[season]),),
            width="stretch",
        )

# ---------------------------------------------------------------------------
# ЖУРНАЛ ПАРТИЙ
# ---------------------------------------------------------------------------

elif menu == "Журнал партий":
    from collections import Counter

    page_hero(
        "📅",
        "Журнал партий",
        "Записывай сыгранные партии, победителей и заметки — чтобы не потерять историю вечеров",
        "История игр",
    )

    entries = load_journal()
    players = load_players()

    # --- Редактирование записи ---
    edit_id = st.session_state.get("journal_edit_id")
    editing = (
        next((e for e in entries if str(e.get("id", "")) == str(edit_id)), None)
        if edit_id
        else None
    )
    if editing:
        with st.container(key="journal_edit"):
            st.markdown(
                """
                <div class="section-head" style="margin-top:0;">
                    <div>
                        <div class="section-title">✏️ Редактирование записи</div>
                        <div class="section-sub">Измените данные партии и сохраните</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            e_date = journal_entry_date(editing)
            e_date_value = e_date if e_date != date.min else date.today()
            e_date_input = st.date_input("Дата партии", value=e_date_value, key="edit_date")

            try:
                e_players_value = int(editing.get("players") or 4)
            except (TypeError, ValueError):
                e_players_value = 4
            e_players_input = st.number_input(
                "Количество игроков", min_value=1, max_value=30,
                value=max(1, min(30, e_players_value)), step=1, key="edit_players",
            )

            edit_options = games_journal_options()
            e_game = str(editing.get("game", "")).strip()
            e_index = edit_options.index(e_game) if e_game in edit_options else len(edit_options) - 1
            e_game_choice = st.selectbox("Игра", options=edit_options, index=e_index, key="edit_game_select")
            if e_game_choice == "Другая игра (ввести вручную)":
                e_game_name = st.text_input(
                    "Название игры",
                    value="" if e_game in edit_options else e_game,
                    key="edit_game_manual",
                )
            else:
                e_game_name = e_game_choice

            e_winner_raw = str(editing.get("winner", "")).strip()
            e_is_team = e_winner_raw.startswith("Команда:")
            e_winner_mode = st.radio(
                "Победитель", ["Игрок", "Команда"], horizontal=True,
                index=1 if e_is_team else 0, key="edit_winner_mode",
            )
            if e_winner_mode == "Игрок":
                e_winner_name = st.text_input(
                    "Имя победителя", value="" if e_is_team else e_winner_raw, key="edit_winner"
                )
            else:
                e_team_name = st.text_input(
                    "Название команды",
                    value=e_winner_raw.replace("Команда: ", "", 1) if e_is_team else "",
                    key="edit_team",
                )
                e_winner_name = f"Команда: {e_team_name.strip()}" if e_team_name.strip() else "Команда"

            e_notes = st.text_area(
                "Заметки о партии", value=str(editing.get("notes", "") or ""),
                key="edit_notes", height=90,
            )

            e_saved_names = []
            raw_saved = editing.get("participants")
            if isinstance(raw_saved, list):
                e_saved_names = [str(n).strip() for n in raw_saved if str(n).strip()]
            if not e_saved_names:
                saved_winner = str(editing.get("winner", "")).strip()
                if saved_winner and not saved_winner.startswith("Команда:"):
                    e_saved_names = [saved_winner]
            if players:
                e_selected_players = st.multiselect(
                    "Игроки в партии", options=player_options(players),
                    default=e_saved_names, key="edit_participants",
                )
                e_participants = [str(x).split(" ", 1)[-1] for x in e_selected_players]
            else:
                e_names_raw = st.text_input(
                    "Игроки в партии (через запятую)",
                    value=", ".join(e_saved_names), key="edit_participants_manual",
                )
                e_participants = [x.strip() for x in e_names_raw.split(",") if x.strip()]

            c_save, c_cancel = st.columns([1, 1])
            with c_save:
                if st.button("💾 Сохранить изменения", type="primary", width="stretch", key="edit_save_btn"):
                    clean_game = str(e_game_name).strip()
                    if not clean_game or clean_game == "Другая игра (ввести вручную)":
                        st.warning("Укажите название игры.")
                    else:
                        patch = {
                            "date": e_date_input.isoformat(),
                            "game": clean_game,
                            "players": int(e_players_input),
                            "winner": str(e_winner_name).strip() or "Не записан",
                            "notes": str(e_notes).strip(),
                            "participants": e_participants,
                        }
                        updated_entries = []
                        for item in entries:
                            if str(item.get("id", "")) == str(edit_id):
                                merged = dict(item)
                                merged.update(patch)
                                updated_entries.append(merged)
                            else:
                                updated_entries.append(item)
                        save_journal(updated_entries)
                        st.session_state.pop("journal_edit_id", None)
                        st.toast("Запись обновлена")
                        st.rerun()
            with c_cancel:
                if st.button("Отмена", width="stretch", key="edit_cancel_btn"):
                    st.session_state.pop("journal_edit_id", None)
                    st.rerun()

    # Статистика
    total_games = len(entries)
    game_counts = Counter(
        str(e.get("game", "")).strip() for e in entries if str(e.get("game", "")).strip()
    )
    winner_counts = Counter(
        str(e.get("winner", "")).strip() for e in entries if str(e.get("winner", "")).strip()
    )
    player_win_counts = Counter(
        str(e.get("winner", "")).strip()
        for e in entries
        if str(e.get("winner", "")).strip() and not str(e.get("winner", "")).strip().startswith("Команда:")
    )
    top_players = player_win_counts.most_common(5)
    most_game, most_game_n = game_counts.most_common(1)[0] if game_counts else ("—", 0)
    most_winner, most_winner_n = winner_counts.most_common(1)[0] if winner_counts else ("—", 0)
    win_game_counts = Counter(
        f"{str(e.get('game', '')).strip()} — {str(e.get('winner', '')).strip()}"
        for e in entries
        if str(e.get("game", "")).strip() and str(e.get("winner", "")).strip()
    )
    most_win_game, most_win_game_n = (
        win_game_counts.most_common(1)[0] if win_game_counts else ("—", 0)
    )

    st.markdown(
        f"""
        <div class="stat-grid" style="margin-bottom:16px;">
            <div class="stat-card"><div class="stat-value">{total_games}</div><div class="stat-label">Всего партий</div></div>
            <div class="stat-card"><div class="stat-value" style="font-size:1rem; line-height:1.25;">{html.escape(str(most_game))}</div><div class="stat-label">Самая частая игра · {most_game_n}</div></div>
            <div class="stat-card"><div class="stat-value" style="font-size:1rem; line-height:1.25;">{html.escape(str(most_winner))}</div><div class="stat-label">Частый победитель · {most_winner_n}</div></div>
            <div class="stat-card"><div class="stat-value" style="font-size:1rem; line-height:1.25;">{html.escape(str(most_win_game))}</div><div class="stat-label">Частая игра-победитель · {most_win_game_n}</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Топ-3 игр, топ игроков и график по месяцам
    if entries:
        top3 = game_counts.most_common(3)
        top3_html = "".join(
            f'<div class="journal-top3-row"><span>{i + 1}. {html.escape(name)}</span><b>{count}</b></div>'
            for i, (name, count) in enumerate(top3)
        )
        st.markdown(
            f'<div class="note-card journal-top3"><div class="note-title">Топ-3 самых частых игр</div>{top3_html}</div>',
            unsafe_allow_html=True,
        )

        if top_players:
            top_players_html = "".join(
                f'<div class="journal-top3-row"><span>{avatar_for_player(name, players)} {html.escape(name)}</span><b>{count} побед</b></div>'
                for name, count in top_players
            )
            st.markdown(
                f'<div class="note-card journal-top3"><div class="note-title">Топ игроков по победам</div>{top_players_html}</div>',
                unsafe_allow_html=True,
            )

        badges = achievement_badges(entries)
        if badges:
            badges_html = "".join(
                f'<div class="journal-achievement-row"><span>{b["icon"]} <b>{html.escape(b["title"])}</b> — {html.escape(b["text"])}</span></div>'
                for b in badges
            )
            st.markdown(
                f'<div class="note-card journal-achievements"><div class="note-title">Ачивки</div>{badges_html}</div>',
                unsafe_allow_html=True,
            )

        month_counts = Counter()
        for entry in entries:
            entry_day = journal_entry_date(entry)
            if entry_day != date.min:
                month_counts[entry_day.strftime("%Y-%m")] += 1
        if month_counts:
            months = sorted(month_counts)[-6:]
            with st.container(key="journal_chart_box"):
                st.markdown(
                    '<div class="journal-chart-title">Партии по месяцам</div>',
                    unsafe_allow_html=True,
                )
                st.bar_chart({month: month_counts[month] for month in months})

    st.markdown(
        """
        <div class="section-head">
            <div>
                <div class="section-title">Добавить партию</div>
                <div class="section-sub">Игру можно выбрать из коллекции или ввести свою</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(key="journal_add"):
        c_date, c_players = st.columns([1, 1])
        with c_date:
            play_date = st.date_input("Дата партии", value=date.today(), key="journal_date")
        with c_players:
            players_count = st.number_input("Количество игроков", min_value=1, max_value=30, value=4, step=1, key="journal_players")

        options = games_journal_options()
        game_choice = st.selectbox("Игра", options=options, key="journal_game_select")
        if game_choice == "Другая игра (ввести вручную)":
            game_name = st.text_input("Название игры", placeholder="Например, свою игру", key="journal_game_manual")
        else:
            game_name = game_choice

        c_winner, c_team = st.columns([2, 1])
        with c_winner:
            winner_mode = st.radio(
                "Победитель",
                ["Игрок", "Команда"],
                horizontal=True,
                key="journal_winner_mode",
            )
        with c_team:
            team_name = st.text_input("Название команды", placeholder="Команда", key="journal_team") if winner_mode == "Команда" else ""

        if winner_mode == "Игрок":
            if players:
                winner_pick = st.selectbox("Победитель (из профилей)", options=["— не выбран —"] + player_options(players), key="journal_winner_select")
                manual_winner = st.text_input("Или имя вручную", placeholder="Например, Миша", key="journal_winner_manual")
                if manual_winner.strip():
                    winner_name = manual_winner.strip()
                elif winner_pick != "— не выбран —":
                    winner_name = str(winner_pick).split(" ", 1)[-1]
                else:
                    winner_name = ""
            else:
                winner_name = st.text_input("Имя победителя", placeholder="Например, Миша", key="journal_winner")
        else:
            winner_name = f"Команда: {team_name.strip()}" if team_name.strip() else "Команда"

        selected_participants = []
        if players:
            selected = st.multiselect("Игроки в партии (из профилей)", options=player_options(players), key="journal_participants")
            selected_participants = [str(x).split(" ", 1)[-1] for x in selected]
        else:
            raw_names = st.text_input("Игроки в партии (через запятую)", placeholder="Миша, Аня, Олег", key="journal_participants_manual")
            selected_participants = [x.strip() for x in raw_names.split(",") if x.strip()]

        notes = st.text_area("Заметки о партии", placeholder="Счёт, запомнившиеся моменты, события…", key="journal_notes", height=90)

        if st.button("➕ Добавить в журнал", type="primary", width="stretch", key="journal_add_btn"):
            clean_game = str(game_name).strip() if game_name else ""
            if not clean_game or clean_game == "Другая игра (ввести вручную)":
                st.warning("Укажите название игры.")
            else:
                entry = {
                    "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
                    "date": play_date.isoformat(),
                    "game": clean_game,
                    "players": int(players_count),
                    "winner": str(winner_name).strip() or "Не записан",
                    "notes": str(notes).strip(),
                    "participants": selected_participants,
                    "created_at": datetime.now().isoformat(timespec="seconds"),
                }
                updated = [entry] + [e for e in entries if str(e.get("id", "")) != entry["id"]]
                save_journal(updated)
                st.toast(f"Партия «{clean_game}» добавлена")
                st.rerun()

    # Экспорт / импорт
    st.markdown(
        """
        <div class="section-head" style="margin-top:20px;">
            <div>
                <div class="section-title">Экспорт и импорт</div>
                <div class="section-sub">Можно сохранить журнал в JSON и загрузить его обратно</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    ex_col, im_col = st.columns([1, 2])
    with ex_col:
        st.download_button(
            "⬇️ Экспортировать журнал (JSON)",
            data=json.dumps(entries, ensure_ascii=False, indent=2),
            file_name="games_journal.json",
            mime="application/json",
            use_container_width=True,
            key="journal_export_btn",
        )
    with im_col:
        import_file = st.file_uploader("Импортировать журнал (JSON)", type=["json"], key="journal_import_file")
        import_mode = st.radio("Режим импорта", ["Добавить к текущему", "Заменить текущий"], horizontal=True, key="journal_import_mode")
        if st.button("Импортировать", key="journal_import_btn"):
            if not import_file:
                st.warning("Выберите JSON-файл для импорта.")
            else:
                try:
                    payload = json.loads(import_file.getvalue().decode("utf-8"))
                    imported = payload if isinstance(payload, list) else []
                    imported = [x for x in imported if isinstance(x, dict)]
                    if import_mode == "Заменить текущий":
                        merged = imported
                    else:
                        seen = {str(e.get("id", "")) for e in entries}
                        merged = list(entries)
                        for item in imported:
                            item_id = str(item.get("id", "")).strip() or datetime.now().strftime("%Y%m%d%H%M%S%f")
                            item["id"] = item_id
                            if item_id not in seen:
                                merged.append(item)
                                seen.add(item_id)
                    save_journal(merged)
                    st.toast("Журнал импортирован")
                    st.rerun()
                except Exception:
                    st.warning("Не удалось прочитать файл. Проверьте, что это корректный JSON журнала.")

    st.markdown(
        """
        <div class="section-head" style="margin-top:20px;">
            <div>
                <div class="section-title">История партий</div>
                <div class="section-sub">Фильтр по игре и сортировка по дате</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_filter, col_sort = st.columns([2, 1])
    with col_filter:
        known_games = sorted({str(e.get("game", "")).strip() for e in entries if str(e.get("game", "")).strip()})
        game_filter = st.selectbox(
            "Фильтр по игре", ["Все игры"] + known_games, key="journal_filter"
        )
    with col_sort:
        sort_option = st.selectbox(
            "Сортировка", ["Сначала новые", "Сначала старые"], key="journal_sort"
        )

    visible_entries = [
        e for e in entries
        if game_filter == "Все игры" or str(e.get("game", "")).strip() == game_filter
    ]
    visible_entries.sort(
        key=lambda e: (
            journal_entry_date(e),
            str(e.get("created_at", "") or ""),
            str(e.get("id", "") or ""),
        ),
        reverse=(sort_option == "Сначала новые"),
    )

    if not visible_entries:
        st.info("Пока нет записей. Добавьте первую партию выше.")
    else:
        for idx, entry in enumerate(visible_entries):
            entry_id = str(entry.get("id", idx))
            with st.container(key=f"journal_entry_{idx}"):
                participants = entry.get("participants") if isinstance(entry.get("participants"), list) else []
                participants_html = ""
                if participants:
                    names = ", ".join(str(x) for x in participants[:8])
                    participants_html = f'<div class="journal-entry-notes">👤 Игроки: {html.escape(names)}</div>'
                st.markdown(
                    f"""
                    <div class="journal-entry">
                        <div class="journal-entry-head">
                            <span class="journal-entry-game">{html.escape(str(entry.get("game", "Игра")))}</span>
                            <span class="journal-entry-date">{html.escape(str(entry.get("date", "")))}</span>
                        </div>
                        <div class="journal-entry-meta">
                            <span>👥 {html.escape(str(entry.get("players", "—")))} игроков</span>
                            <span>🏆 {html.escape(str(entry.get("winner", "—")))}</span>
                        </div>
                        {participants_html}
                        <div class="journal-entry-notes">{html.escape(str(entry.get("notes", "") or "Без заметок"))}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                c_edit, c_del = st.columns([1, 1])
                with c_edit:
                    if st.button("✏️ Изменить", key=f"journal_edit_{idx}", use_container_width=True):
                        st.session_state.journal_edit_id = entry_id
                        st.rerun()
                with c_del:
                    if st.button("🗑 Удалить", key=f"journal_del_{idx}", use_container_width=True):
                        save_journal([e for e in entries if str(e.get("id", "")) != entry_id])
                        st.toast("Запись удалена")
                        st.rerun()

# --- ПРОФИЛИ ИГРОКОВ ---
elif menu == "Профили игроков":
    from collections import Counter

    page_hero("👥", "Профили игроков", "Сохраняйте игроков с аватаром-эмодзи и выбирайте их при добавлении партий", "Игроки")
    players = load_players()
    entries = load_journal()
    wins = Counter(
        str(e.get("winner", "")).strip()
        for e in entries
        if str(e.get("winner", "")).strip() and not str(e.get("winner", "")).strip().startswith("Команда:")
    )
    played = Counter()
    for e in entries:
        raw = e.get("participants")
        if isinstance(raw, list):
            for n in raw:
                name = str(n).strip()
                if name:
                    played[name] += 1

    st.markdown(
        """
        <div class="section-head">
            <div>
                <div class="section-title">Добавить игрока</div>
                <div class="section-sub">Имя и аватар-эмодзи используются в журнале партий</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.container(key="players_add"):
        c_name, c_avatar = st.columns([2, 1])
        with c_name:
            new_name = st.text_input("Имя игрока", placeholder="Например, Миша", key="player_name")
        with c_avatar:
            new_avatar = st.selectbox("Аватар", DEFAULT_AVATARS, key="player_avatar")
        if st.button("➕ Добавить игрока", type="primary", width="stretch", key="player_add_btn"):
            clean = str(new_name).strip()
            if not clean:
                st.warning("Введите имя игрока.")
            elif any(clean.lower() == str(p.get("name", "")).strip().lower() for p in players):
                st.warning("Такой игрок уже есть в списке.")
            else:
                save_players(players + [{"name": clean, "avatar": new_avatar}])
                st.toast(f"Игрок {clean} добавлен")
                st.rerun()

    st.markdown(
        """
        <div class="section-head" style="margin-top:20px;">
            <div>
                <div class="section-title">Список игроков</div>
                <div class="section-sub">Победы считаются по журналу партий</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not players:
        st.info("Пока нет профилей. Добавьте игроков выше — потом их можно будет выбирать в журнале.")
    else:
        for i, p in enumerate(players):
            name = str(p.get("name", ""))
            avatar = str(p.get("avatar", "🎲"))
            w = wins.get(name, 0)
            g = played.get(name, 0)
            with st.container(key=f"player_{i}"):
                st.markdown(
                    f"""
                    <div class="player-card">
                        <div class="player-card-head">
                            <span class="player-avatar">{html.escape(avatar)}</span>
                            <span class="player-name">{html.escape(name)}</span>
                        </div>
                        <div class="player-stats">🏆 Побед: {w} · 🎲 Участий (по отметкам): {g}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button("Удалить игрока", key=f"player_del_{i}"):
                    save_players([x for j, x in enumerate(players) if j != i])
                    st.toast("Игрок удалён")
                    st.rerun()

# --- МОЯ КОЛЛЕКЦИЯ ---
if menu == "Моя коллекция":
    page_hero("📚", "Моя коллекция", "Личная библиотека: статистика, поиск и категории", "Коллекция")

    # Статистика
    st.markdown(
        """
        <div class="section-head">
            <div>
                <div class="section-title">Итоги коллекции</div>
                <div class="section-sub">Краткая сводка по библиотеке</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="stat-grid" style="margin-bottom:10px;">
            <div class="stat-card"><div class="stat-value">46</div><div class="stat-label">Всего позиций</div></div>
            <div class="stat-card"><div class="stat-value">38 884 ₽</div><div class="stat-label">Потрачено</div></div>
            <div class="stat-card"><div class="stat-value">93 754 ₽</div><div class="stat-label">Текущая стоимость</div></div>
        </div>
        <div class="note-card" style="margin-top:0;">
            <div class="note-title">Чистая экономия</div>
            <div class="note-text"><span style="color:#8ff0a8; font-weight:800; font-size:20px;">54 870 ₽</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

    # Панель фильтров и сортировки
    col_search, col_sort = st.columns([3, 1])
    with col_search:
        search_query = st.text_input("🔍 Поиск по коллекции:", "")
    with col_sort:
        sort_option = st.selectbox("Сортировка:", ["По категориям", "По алфавиту", "Только с правилами"])

    st.write("---")

    # Логика сортировки и фильтрации
    if sort_option == "Только с правилами":
        games_with_rules = []
        for category, games in COLLECTION.items():
            for game in games:
                if any(key in game for key in QUICK_RULES.keys()):
                    if search_query.lower() in game.lower() or search_query == "":
                        games_with_rules.append(game)
        
        if games_with_rules:
            st.markdown(
                """
                <div class="section-head">
                    <div>
                        <div class="section-title">Игры с правилами</div>
                        <div class="section-sub">Можно открыть краткие правила</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            for i, game in enumerate(games_with_rules):
                with st.container(key=f"coll_rules_card_{game}_{i}"):
                    st.markdown(f"""
                    <div class="game-card-head">
                        <div class="game-card-ico">📖</div>
                        <div class="game-card-name">{game}</div>
                    </div>
                    <div class="game-card-meta" style="margin-bottom:8px;">Правила доступны</div>
                    """, unsafe_allow_html=True)
                    rule_col, pin_col = st.columns([1.4, 1], gap="small")
                    with rule_col:
                        if st.button("Открыть правила", key=f"rules_{game}_{i}", use_container_width=True):
                            open_quick_rules(game)
                    with pin_col:
                        pin_toggle_button(game, f"pin_rules_{game}_{i}")
        else:
            st.info("Игры с правилами не найдены.")

    elif sort_option == "По алфавиту":
        all_games = []
        for category, games in COLLECTION.items():
            for game in games:
                if search_query.lower() in game.lower() or search_query == "":
                    all_games.append(game)
        
        all_games.sort()
        
        if all_games:
            st.markdown(f"#### 🔤 Все игры (по алфавиту)")
            for i, game in enumerate(all_games):
                has_rules = any(key in game for key in QUICK_RULES.keys())
                with st.container(key=f"coll_alpha_card_{i}"):
                    st.markdown(f"""
                    <div class="game-card-head">
                        <div class="game-card-ico">🎲</div>
                        <div class="game-card-name">{game}</div>
                    </div>
                    <div class="game-card-meta" style="margin-bottom:8px;">{'Правила доступны' if has_rules else 'Без правил'}</div>
                    """, unsafe_allow_html=True)
                    rule_col, pin_col = st.columns([1.4, 1], gap="small")
                    with rule_col:
                        if st.button("Подробнее", key=f"alpha_{game}_{i}", use_container_width=True):
                            open_quick_rules(game)
                    with pin_col:
                        pin_toggle_button(game, f"pin_alpha_{game}_{i}")
        else:
            st.info("Игры не найдены.")

    else: # По категориям
        for category, games in COLLECTION.items():
            filtered_games = [g for g in games if search_query.lower() in g.lower() or search_query == ""]
            if filtered_games:
                st.markdown(
                    f"""
                    <div class="section-head">
                        <div>
                            <div class="section-title">{category}</div>
                            <div class="section-sub">{len(filtered_games)} игр</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                for i, game in enumerate(filtered_games):
                    has_rules = any(key in game for key in QUICK_RULES.keys())
                    with st.container(key=f"coll_cat_{category}_{i}"):
                        st.markdown(f"""
                        <div class="game-card-head">
                            <div class="game-card-ico">🎲</div>
                            <div class="game-card-name">{game}</div>
                        </div>
                        <div class="game-card-meta" style="margin-bottom:8px;">{'Правила доступны' if has_rules else 'Без правил'}</div>
                        """, unsafe_allow_html=True)
                        rule_col, pin_col = st.columns([1.4, 1], gap="small")
                        with rule_col:
                            if st.button("Подробнее", key=f"coll_{category}_{game}_{i}", use_container_width=True):
                                open_quick_rules(game)
                        with pin_col:
                            pin_toggle_button(game, f"pin_cat_{category}_{game}_{i}")
                st.write("")


# --- ГЕРОИ ---
if menu == "Герои":
    page_hero("🗺️", "Герои", "Цифровая настолка: стратегия, карта и экономика", "Приключение")

    st.markdown(
        """
        <div class="note-card" style="margin-bottom:14px; text-align:center;">
            <div style="font-size:56px; line-height:1; margin-bottom:12px;">⚔️</div>
            <div class="note-title" style="font-size:24px; margin-bottom:8px;">Добро пожаловать в Героев!</div>
            <div class="note-text" style="max-width:640px; margin:0 auto;">
                Исследуйте карту, сражайтесь с монстрами, собирайте ресурсы и развивайте свои фракции.
                Полноценная игра уже доступна по кнопке ниже.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.link_button(
        "🚀 Открыть игру «Герои»",
        "https://heroes-game-ipfnjx2x6z8gxg3v8wbpzf.streamlit.app/",
        use_container_width=True,
    )

    st.markdown(
        """
        <div class="section-head" style="margin-top:18px;">
            <div>
                <div class="section-title">Ресурсы (превью)</div>
                <div class="section-sub">Стартовые значения</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="stat-grid">
            <div class="stat-card"><div class="stat-value">5</div><div class="stat-label">Золото</div></div>
            <div class="stat-card"><div class="stat-value">5</div><div class="stat-label">Дерево</div></div>
            <div class="stat-card"><div class="stat-value">5</div><div class="stat-label">Железо</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Общее модальное окно правил (главная / коллекция)
render_quick_rules_modal()
