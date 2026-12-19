# unmatched_tab.py
import random
import streamlit as st

UNMATCHED_SETS = [
    {"name": "Tom 1",                    "hero": "—",                  "ability": "—", "difficulty": "Средне"},
    {"name": "Робин Гуд Бингфут",        "hero": "Робин Гуд / Бингфут", "ability": "—", "difficulty": "Средне"},
    {"name": "Удивительные приключения", "hero": "—",                  "ability": "—", "difficulty": "Средне"},
    {"name": "Удары судьбы",             "hero": "—",                  "ability": "—", "difficulty": "Средне"},
    {"name": "Шапочка Беовульф",         "hero": "—",                  "ability": "—", "difficulty": "Средне"},
    {"name": "Дедпул и Брюс Ли",         "hero": "Дедпул / Брюс Ли",   "ability": "—", "difficulty": "Средне"},
    {"name": "Tom 3",                    "hero": "—",                  "ability": "—", "difficulty": "Средне"},
    {"name": "Джин и Гудини (подарок)",  "hero": "Джин / Гудини",      "ability": "—", "difficulty": "Средне"},
    {"name": "Тирекс",                   "hero": "Тирекс",             "ability": "—", "difficulty": "Средне"},
]

DEFAULT_RULES = (
    "Общие правила Unmatched: у каждого героя своя колода; "
    "ход состоит из маневра и действия; бой решается картами; "
    "победа — снизить HP противника до 0."
)


def _format_rules(rules):
    """Приводит правила к читаемому тексту: dict -> строки 'Ключ: значение'."""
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
def render_unmatched_tab(rules_text=None):
    st.header("⚔️ Unmatched")

    if "unmatched_owned" not in st.session_state:
        st.session_state["unmatched_owned"] = {s["name"]: True for s in UNMATCHED_SETS}
    if "unmatched_hp" not in st.session_state:
        st.session_state["unmatched_hp"] = 20
    if "unmatched_deck" not in st.session_state:
        st.session_state["unmatched_deck"] = 30
    if "show_unmatched_rules" not in st.session_state:
        st.session_state["show_unmatched_rules"] = False

    cols = st.columns(3)
    for i, s in enumerate(UNMATCHED_SETS):
        with cols[i % 3]:
            st.markdown(f"### {s['name']}")
            st.write(f"**Герой:** {s['hero']}")
            st.write(f"**Способности:** {s['ability']}")
            st.markdown(f"`{s['difficulty']}`")
            owned_now = st.checkbox(
                "Владею / взял на игру",
                value=st.session_state["unmatched_owned"].get(s["name"], True),
                key=f"unmatched_owned_{i}",
            )
            st.session_state["unmatched_owned"][s["name"]] = owned_now

    st.divider()

    if st.button("📖 Правила Unmatched"):
        st.session_state["show_unmatched_rules"] = not st.session_state["show_unmatched_rules"]

    if st.session_state.get("show_unmatched_rules"):
        with st.expander("Правила Unmatched", expanded=True):
            st.write(_format_rules(rules_text))
        if st.button("Скрыть правила"):
            st.session_state["show_unmatched_rules"] = False
            st.rerun()

    owned = [s for s in UNMATCHED_SETS if st.session_state["unmatched_owned"].get(s["name"])]
    if st.button("🎲 Случайный герой") and owned:
        pick = random.choice(owned)
        st.success(f"Выпал: **{pick['name']}** ({pick['hero']})")

    c1, c2 = st.columns(2)
    with c1:
        st.number_input("HP героя", 1, 40, key="unmatched_hp")
    with c2:
        st.number_input("Карт в колоде", 0, 60, key="unmatched_deck")