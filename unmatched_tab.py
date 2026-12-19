# unmatched_tab.py
import json
import random
from pathlib import Path
import streamlit as st

OFFICIAL_SETS = [
    {"name": "Tom 1",                    "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Робин Гуд Бингфут",        "hero": "Робин Гуд / Бингфут", "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Удивительные приключения", "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Удары судьбы",             "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Шапочка Беовульф",         "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Дедпул и Брюс Ли",         "hero": "Дедпул / Брюс Ли",   "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Tom 3",                    "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Джин и Гудини (подарок)",  "hero": "Джин / Гудини",      "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Тирекс",                   "hero": "Тирекс",             "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
]

DEFAULT_RULES = (
    "Общие правила Unmatched: у каждого героя своя колода; "
    "ход состоит из маневра и действия; бой решается картами; "
    "победа — снизить HP противника до 0."
)

CUSTOM_FILE = Path(__file__).parent / "unmatched_custom.json"

def load_custom_sets():
    if CUSTOM_FILE.exists():
        try:
            return json.loads(CUSTOM_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return []

def save_custom_sets(sets):
    CUSTOM_FILE.write_text(json.dumps(sets, ensure_ascii=False, indent=2), encoding="utf-8")

def _format_rules(rules):
    if rules is None:
        return DEFAULT_RULES
    if isinstance(rules, str):
        return rules
    if isinstance(rules, dict):
        lines = [f"**{k}:** {v}" for k, v in rules.items() if k != "icon"]
        return "\n\n".join(lines) if lines else DEFAULT_RULES
    return str(rules)

def _cards_badge(s):
    done = int(s.get("cards_done", 0) or 0)
    total = int(s.get("cards_total", 30) or 30)
    total = total if total > 0 else 30
    pct = max(0, min(100, round(100 * done / total)))
    if done >= total:
        color = "#2ec4b6"
    elif done >= total * 0.7:
        color = "#ffb703"
    else:
        color = "#ef476f"
    return f"<span style='display:inline-block;padding:2px 10px;border-radius:999px;background:rgba(255,255,255,.06);border:1px solid {color};color:{color};font-size:12px;font-weight:600;'>🃏 {done}/{total} · {pct}%</span>"

def _render_cards(items, prefix):
    if not items:
        st.info("Список пуст. Добавь персонажа ниже.")
        return
    cols = st.columns(3)
    for i, s in enumerate(items):
        with cols[i % 3]:
            st.markdown(f"### {s.get('name', '—')}")
            st.write(f"**Герой:** {s.get('hero', '—')}")
            if s.get("role") and s["role"] != "—":
                st.write(f"**Роль:** {s['role']}")
            st.write(f"**Способности:** {s.get('ability', '—')}")
            st.markdown(f"`{s.get('difficulty', '★★★☆☆')}`")
            st.markdown(_cards_badge(s), unsafe_allow_html=True)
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
    if "custom_sets" not in st.session_state:
        st.session_state["custom_sets"] = load_custom_sets()

    custom_sets = st.session_state["custom_sets"]

    mode = st.radio(
        "Показать:",
        ["Официальные наборы", "Мои персонажи", "Все"],
        horizontal=True,
        key="unmatched_mode",
    )

    if mode == "Официальные наборы":
        _render_cards(OFFICIAL_SETS, "unmatched_official")
    elif mode == "Мои персонажи":
        _render_cards(custom_sets, "unmatched_custom")
    else:
        st.subheader("Официальные наборы")
        _render_cards(OFFICIAL_SETS, "unmatched_official")
        st.subheader("Мои персонажи")
        _render_cards(custom_sets, "unmatched_custom")

    st.divider()

    with st.expander("✏️ Редактор моих персонажей", expanded=False):
        st.caption("Добавляй и редактируй своих героев. Сохраняется в unmatched_custom.json.")
        with st.form("custom_hero_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            with c1:
                name = st.text_input("Имя набора / персонажа", key="hero_name")
                hero = st.text_input("Герой", key="hero_hero")
                role = st.selectbox("Роль", ["Танк", "ДПС", "Хилл", "Другое"], key="hero_role")
            with c2:
                difficulty = st.selectbox("Сложность", ["★☆☆☆☆", "★★☆☆☆", "★★★☆☆", "★★★★☆", "★★★★★"], index=2, key="hero_diff")
                ability = st.text_input("Способности (кратко)", key="hero_ability")
            with c3:
                cards_done = st.number_input("Готово карт", min_value=0, max_value=60, value=30, step=1, key="hero_cards_done")
                cards_total = st.number_input("Всего карт", min_value=1, max_value=60, value=30, step=1, key="hero_cards_total")
            submitted = st.form_submit_button("Добавить / обновить")
            if submitted and name.strip():
                new_entry = {
                    "name": name.strip(),
                    "hero": hero.strip() or name.strip(),
                    "role": role,
                    "difficulty": difficulty,
                    "ability": ability.strip() or "—",
                    "cards_done": int(cards_done),
                    "cards_total": int(cards_total),
                }
                updated = [s for s in custom_sets if s.get("name") != new_entry["name"]]
                updated.append(new_entry)
                st.session_state["custom_sets"] = updated
                save_custom_sets(updated)
                st.success(f"Сохранено: {new_entry['name']}")
                st.rerun()

        if custom_sets:
            names = [s.get("name", "—") for s in custom_sets]
            to_delete = st.selectbox("Удалить персонажа", ["—"] + names, key="hero_delete")
            if to_delete != "—" and st.button("Удалить", key="hero_delete_btn"):
                remaining = [s for s in custom_sets if s.get("name") != to_delete]
                st.session_state["custom_sets"] = remaining
                save_custom_sets(remaining)
                st.success(f"Удалён: {to_delete}")
                st.rerun()

    if st.button("📖 Правила Unmatched"):
        st.session_state["show_unmatched_rules"] = not st.session_state["show_unmatched_rules"]

    if st.session_state.get("show_unmatched_rules"):
        with st.expander("Правила Unmatched", expanded=True):
            st.write(_format_rules(rules_text))
        if st.button("Скрыть правила"):
            st.session_state["show_unmatched_rules"] = False
            st.rerun()

    pool = []
    if mode in ("Официальные наборы", "Все"):
        pool += OFFICIAL_SETS
    if mode in ("Мои персонажи", "Все"):
        pool += custom_sets

    if st.button("🎲 Случайный герой") and pool:
        pick = random.choice(pool)
        role = f" ({pick.get('role')})" if pick.get("role") and pick["role"] != "—" else ""
        st.success(f"Выпал: **{pick.get('name')}**{role} — {pick.get('hero')}")

    c1, c2 = st.columns(2)
    with c1:
        st.number_input("HP героя", 1, 40, key="unmatched_hp")
    with c2:
        st.number_input("Карт в колоде", 0, 60, key="unmatched_deck")