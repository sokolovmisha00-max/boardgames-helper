# unmatched_tab.py
import random
import streamlit as st

# Официальные / имеющиеся наборы
OFFICIAL_SETS = [
    {"name": "Tom 1",                    "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
    {"name": "Робин Гуд Бингфут",        "hero": "Робин Гуд / Бингфут", "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
    {"name": "Удивительные приключения", "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
    {"name": "Удары судьбы",             "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
    {"name": "Шапочка Беовульф",         "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
    {"name": "Дедпул и Брюс Ли",         "hero": "Дедпул / Брюс Ли",   "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
    {"name": "Tom 3",                    "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
    {"name": "Джин и Гудини (подарок)",  "hero": "Джин / Гудини",      "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
    {"name": "Тирекс",                   "hero": "Тирекс",             "role": "—",    "difficulty": "★★★☆☆", "ability": "—"},
]

# Твои кастомные персонажи (по скриншотам)
CUSTOM_SETS = [
    # --- ТАНКИ ---
    {"name": "Веном",              "hero": "Веном",         "role": "Танк", "difficulty": "★★★☆☆", "ability": "Симбиот · живучесть"},
    {"name": "Халк",               "hero": "Халк",          "role": "Танк", "difficulty": "★★★★☆", "ability": "Ярость · сокрушение"},
    {"name": "Грут",               "hero": "Грут",          "role": "Танк", "difficulty": "★★★★☆", "ability": "Регенерация · корни"},
    {"name": "Доктор Стрэндж",     "hero": "Доктор Стрэндж","role": "Танк", "difficulty": "★★★★☆", "ability": "Магия · порталы"},
    {"name": "Тор",                "hero": "Тор",           "role": "Танк", "difficulty": "★★★★☆", "ability": "Молот · молнии"},
    {"name": "Пени",               "hero": "Пени",          "role": "Танк", "difficulty": "★★★★☆", "ability": "Технологии · щит"},
    {"name": "Звёздный",           "hero": "Звёздный",      "role": "Танк", "difficulty": "★★★★☆", "ability": "Космос · защита"},

    # --- ДПС ---
    {"name": "Алая Ведьма",        "hero": "Алая Ведьма",   "role": "ДПС",  "difficulty": "★★★★☆", "ability": "Хаос · магия"},
    {"name": "Соколиный Глаз",     "hero": "Соколиный Глаз","role": "ДПС",  "difficulty": "★★★★☆", "ability": "Точность · стрельба"},
    {"name": "Нэмор",              "hero": "Нэмор",         "role": "ДПС",  "difficulty": "★★★★☆", "ability": "Море · трезубец"},
    {"name": "Хэла",               "hero": "Хэла",          "role": "ДПС",  "difficulty": "★★★★☆", "ability": "Клинки · тьма"},
    {"name": "Белка",              "hero": "Белка",         "role": "ДПС",  "difficulty": "★★★★☆", "ability": "Прыжки · ловкость"},
    {"name": "Баки",               "hero": "Баки",          "role": "ДПС",  "difficulty": "★★★☆☆", "ability": "Щит · рука"},
    {"name": "Лунный",             "hero": "Лунный",        "role": "ДПС",  "difficulty": "★★★★☆", "ability": "Луна · трансформация"},
    {"name": "Каратель",           "hero": "Каратель",      "role": "ДПС",  "difficulty": "★★★★☆", "ability": "Оружие · расплата"},

    # --- ХИЛЛЫ ---
    {"name": "Ракета",             "hero": "Ракета",        "role": "Хилл", "difficulty": "★★★☆☆", "ability": "Изобретения · поддержка"},
    {"name": "Локи",               "hero": "Локи",          "role": "Хилл", "difficulty": "★★★★☆", "ability": "Иллюзии · обман"},
    {"name": "Плащ и Кинжал",      "hero": "Плащ и Кинжал", "role": "Хилл", "difficulty": "★★★☆☆", "ability": "Свет · тьма"},
    {"name": "Гамбит",             "hero": "Гамбит",        "role": "Хилл", "difficulty": "★★★☆☆", "ability": "Карты · взрыв"},
    {"name": "Невидимка",          "hero": "Невидимка",     "role": "Хилл", "difficulty": "★★★☆☆", "ability": "Невидимость · щит"},
    {"name": "Джефф",              "hero": "Джефф",         "role": "Хилл", "difficulty": "★★★☆☆", "ability": "Акула · поддержка"},
    {"name": "Адам Уорлок",        "hero": "Адам Уорлок",   "role": "Хилл", "difficulty": "★★★★☆", "ability": "Космос · защита"},
    {"name": "Адам Уорлок (альт.)","hero": "Адам Уорлок",   "role": "Хилл", "difficulty": "★★★★☆", "ability": "Космос · защита"},
]

DEFAULT_RULES = (
    "Общие правила Unmatched: у каждого героя своя колода; "
    "ход состоит из маневра и действия; бой решается картами; "
    "победа — снизить HP противника до 0."
)

def _format_rules(rules):
    if rules is None:
        return DEFAULT_RULES
    if isinstance(rules, str):
        return rules
    if isinstance(rules, dict):
        lines = []
        for k, v in rules.items():
            if k == "icon":
                continue
            lines.append(f"**{k}:** {v}")
        return "\n\n".join(lines) if lines else DEFAULT_RULES
    return str(rules)

def _render_cards(items, prefix):
    cols = st.columns(3)
    for i, s in enumerate(items):
        with cols[i % 3]:
            st.markdown(f"### {s['name']}")
            st.write(f"**Герой:** {s['hero']}")
            if s.get("role") and s["role"] != "—":
                st.write(f"**Роль:** {s['role']}")
            st.write(f"**Способности:** {s['ability']}")
            st.markdown(f"`{s['difficulty']}`")
            key = f"{prefix}_owned_{i}"
            if key not in st.session_state:
                st.session_state[key] = True
            st.checkbox("Владею / взял на игру", key=key)

def render_unmatched_tab(rules_text=None):
    st.header("⚔️ Unmatched")

    if "unmatched_hp" not in st.session_state:
        st.session_state["unmatched_hp"] = 20
    if "unmatched_deck" not in st.session_state:
        st.session_state["unmatched_deck"] = 30
    if "show_unmatched_rules" not in st.session_state:
        st.session_state["show_unmatched_rules"] = False

    mode = st.radio(
        "Показать:",
        ["Официальные наборы", "Мои персонажи", "Все"],
        horizontal=True,
        key="unmatched_mode",
    )

    if mode == "Официальные наборы":
        _render_cards(OFFICIAL_SETS, "unmatched_official")
    elif mode == "Мои персонажи":
        _render_cards(CUSTOM_SETS, "unmatched_custom")
    else:
        st.subheader("Официальные наборы")
        _render_cards(OFFICIAL_SETS, "unmatched_official")
        st.subheader("Мои персонажи")
        _render_cards(CUSTOM_SETS, "unmatched_custom")

    st.divider()

    if st.button("📖 Правила Unmatched"):
        st.session_state["show_unmatched_rules"] = not st.session_state["show_unmatched_rules"]

    if st.session_state.get("show_unmatched_rules"):
        with st.expander("Правила Unmatched", expanded=True):
            st.write(_format_rules(rules_text))
        if st.button("Скрыть правила"):
            st.session_state["show_unmatched_rules"] = False
            st.rerun()

    # Случайный герой — из выбранного режима
    pool = []
    if mode in ("Официальные наборы", "Все"):
        pool += OFFICIAL_SETS
    if mode in ("Мои персонажи", "Все"):
        pool += CUSTOM_SETS

    if st.button("🎲 Случайный герой") and pool:
        pick = random.choice(pool)
        role = f" ({pick['role']})" if pick.get("role") and pick["role"] != "—" else ""
        st.success(f"Выпал: **{pick['name']}**{role} — {pick['hero']}")

    c1, c2 = st.columns(2)
    with c1:
        st.number_input("HP героя", 1, 40, key="unmatched_hp")
    with c2:
        st.number_input("Карт в колоде", 0, 60, key="unmatched_deck")