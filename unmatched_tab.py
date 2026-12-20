# unmatched_tab.py
import json
import random
from pathlib import Path
import streamlit as st
import html as _html
from unmatched_virtual_deck import render_virtual_deck

OFFICIAL_SETS = [
    {"name": "Tom 1",                    "hero": "Том 1",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Робин Гуд Бингфут",        "hero": "Робин Гуд / Бингфут", "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Удивительные приключения", "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Удары судьбы",             "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Шапочка Беовульф",         "hero": "—",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Дедпул и Брюс Ли",         "hero": "Дедпул / Брюс Ли",   "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
    {"name": "Tom 3",                    "hero": "Том 3",                  "role": "—",    "difficulty": "★★★☆☆", "ability": "—", "cards_done": 30, "cards_total": 30},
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

def _esc(text):
    return _html.escape(str(text if text is not None else ""))

def _role_colors(role):
    r = (role or "").strip().lower()
    if "танк" in r:
        return ("#3a86ff", "#9bf6ff", "🛡")
    if "дпс" in r or "урон" in r:
        return ("#ff006e", "#ffb3c6", "⚔")
    if "хил" in r or "поддерж" in r:
        return ("#2ec4b6", "#c7f9cc", "✚")
    return ("#7b2cbf", "#e0aaff", "★")

def _cards_info(s):
    try:
        done = int(s.get("cards_done", 0) or 0)
    except Exception:
        done = 0
    try:
        total = int(s.get("cards_total", 30) or 30)
    except Exception:
        total = 30
    if total <= 0:
        total = 30
    pct = max(0, min(100, round(100 * done / total)))
    return done, total, pct

def _cards_color(done, total, pct):
    if done >= total:
        return "#2ec4b6"
    if pct >= 70:
        return "#ffb703"
    return "#ef476f"

def _attack_colors(attack_type):
    a = (attack_type or "").strip().lower()
    if "даль" in a:
        return ("#4ea8de", "#a9def9")
    return ("#ff6b35", "#ffb4a2")

def _has_data(s):
    if "has_data" in s:
        return bool(s["has_data"])
    ability = str(s.get("ability", "") or "").strip()
    return ability not in ("", "—", "-")

def _hero_card_html(s, custom=False, idx=0, prefix=""):
    name = _esc(s.get("name", "—"))
    hero = _esc(s.get("hero", "—"))
    ability = _esc(s.get("ability", "—"))
    diff = _esc(s.get("difficulty", "★★★☆☆"))
    role = s.get("role", "—")
    role_esc = _esc(role)
    accent, accent2, role_icon = _role_colors(role)

    has_data = _has_data(s)
    done, total, pct = _cards_info(s)
    card_color = _cards_color(done, total, pct)

    card_extra_class = "" if has_data else " um-card-empty"
    opacity = "" if has_data else "filter:saturate(.65) brightness(.95);"

    role_pill = ""
    if role and role != "—":
        role_pill = (
            f'<span class="um-pill um-pill-role" '
            f'style="border-color:{accent}; color:{accent2}; background:rgba(255,255,255,.04);">'
            f'{role_icon} {role_esc}</span>'
        )

    status_pill = ""
    if not has_data:
        status_pill = '<span class="um-pill um-pill-nodata">⏳ Нет паспорта</span>'
    else:
        status_pill = '<span class="um-pill um-pill-data">✓ Готов</span>'

    custom_pills = ""
    if custom and has_data:
        hp = s.get("hp")
        move = s.get("move")
        attack_type = s.get("attack_type")
        if hp is not None:
            custom_pills += (
                f'<span class="um-pill um-pill-hp" style="border-color:#ff006e; color:#ffb3c6;">'
                f'❤ {_esc(hp)}</span>'
            )
        if move is not None:
            custom_pills += (
                f'<span class="um-pill um-pill-move" style="border-color:#3a86ff; color:#9bf6ff;">'
                f'👟 {_esc(move)}</span>'
            )
        if attack_type:
            atk_col, atk_col2 = _attack_colors(attack_type)
            custom_pills += (
                f'<span class="um-pill um-pill-atk" style="border-color:{atk_col}; color:{atk_col2};">'
                f'⚔ {_esc(attack_type)}</span>'
            )
        minions = s.get("minions")
        if isinstance(minions, dict) and minions.get("name"):
            m_count = minions.get("count", "")
            custom_pills += (
                f'<span class="um-pill um-pill-minions" style="border-color:#c77dff; color:#e0aaff;">'
                f'👥 {_esc(minions.get("name"))} ×{_esc(m_count)}</span>'
            )

    ability_block = ""
    if has_data and ability and ability != "—":
        ability_block = (
            f'<div class="um-ability">'
            f'<span class="um-ability-label">Способности</span>'
            f'<div class="um-ability-text">{ability}</div>'
            f'</div>'
        )

    return (
        f'<div class="um-card{card_extra_class}" style="--um-accent:{accent}; --um-accent2:{accent2}; {opacity}">'
        f'<div class="um-card-top">'
        f'<div class="um-icon" style="border-color:{accent};">{role_icon}</div>'
        f'<div class="um-title-wrap">'
        f'<div class="um-name">{name}</div>'
        f'<div class="um-hero">Герой: {hero}</div>'
        f'</div></div>'
        f'<div class="um-pills">'
        f'{role_pill}'
        f'{status_pill}'
        f'<span class="um-pill um-pill-diff" title="Сложность">{diff}</span>'
        f'<span class="um-pill um-pill-cards" style="border-color:{card_color}; color:{card_color};">'
        f'🃏 {done}/{total} · {pct}%</span>'
        f'{custom_pills}'
        f'</div>'
        f'{ability_block}'
        f'<div class="um-progress">'
        f'<div class="um-progress-bar" style="width:{pct}%; background:linear-gradient(90deg,{accent},{card_color});"></div>'
        f'</div>'
        f'</div>'
    )

def _inject_card_css():
    css = (
        "<style>"
        ".um-card{position:relative;border-radius:18px;padding:16px 16px 14px 16px;margin-bottom:14px;"
        "background:radial-gradient(120% 120% at 0% 0%, rgba(123,44,191,.20), transparent 55%),"
        "linear-gradient(160deg, rgba(255,255,255,.045), rgba(255,255,255,.015));"
        "border:1px solid rgba(255,255,255,.08);box-shadow:0 10px 26px rgba(0,0,0,.35);overflow:hidden;}"
        ".um-card-empty{border-style:dashed; opacity:.85;}"
        ".um-card::before{content:'';position:absolute;inset:0;border-radius:18px;padding:1px;"
        "background:linear-gradient(140deg, var(--um-accent, #7b2cbf), transparent 45%, var(--um-accent2, #c77dff));"
        "-webkit-mask:linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);"
        "-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none;opacity:.55;}"
        ".um-card-top{display:flex;align-items:center;gap:12px;margin-bottom:10px;}"
        ".um-icon{width:42px;height:42px;border-radius:12px;display:flex;align-items:center;justify-content:center;"
        "font-size:20px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.15);flex:0 0 auto;}"
        ".um-title-wrap{min-width:0;}"
        ".um-name{font-size:19px;font-weight:700;line-height:1.15;color:#f5f3ff;letter-spacing:.2px;}"
        ".um-hero{font-size:12.5px;color:#a9a3c2;margin-top:2px;}"
        ".um-pills{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 12px 0;}"
        ".um-pill{display:inline-flex;align-items:center;gap:4px;padding:3px 9px;border-radius:999px;"
        "font-size:12px;font-weight:600;border:1px solid rgba(255,255,255,.14);"
        "background:rgba(255,255,255,.03);color:#dcd6f7;white-space:nowrap;}"
        ".um-pill-diff{letter-spacing:1px;color:#ffe066;border-color:rgba(255,224,102,.35);}"
        ".um-pill-data{border-color:#2ec4b6; color:#c7f9cc; background:rgba(46,196,182,.10);}"
        ".um-pill-nodata{border-color:#8f88ab; color:#c8c2e0; background:rgba(255,255,255,.03); border-style:dashed;}"
        ".um-ability{background:rgba(0,0,0,.22);border:1px solid rgba(255,255,255,.06);border-radius:12px;"
        "padding:9px 11px;margin-bottom:10px;}"
        ".um-ability-label{display:block;font-size:10.5px;text-transform:uppercase;letter-spacing:1.2px;"
        "color:#8f88ab;margin-bottom:3px;}"
        ".um-ability-text{font-size:13.5px;color:#e9e5ff;line-height:1.35;}"
        ".um-progress{height:6px;border-radius:999px;background:rgba(255,255,255,.06);overflow:hidden;}"
        ".um-progress-bar{height:100%;border-radius:999px;transition:width .25s ease;}"
        "@media (max-width: 768px){"
        ".um-card{padding:13px 13px 11px 13px;border-radius:16px;margin-bottom:10px;}"
        ".um-name{font-size:17px;}"
        ".um-icon{width:36px;height:36px;font-size:17px;border-radius:10px;}"
        ".um-ability-text{font-size:13px;}"
        ".um-pill{font-size:11.5px;padding:2px 8px;}"
        "}"
        "div[data-testid='stExpander'] summary{display:flex !important;align-items:center !important;gap:8px !important;}div[data-testid='stExpander'] summary div[data-testid='stExpanderToggleIcon']{display:inline-flex !important;}div[data-testid='stExpander'] summary span{display:inline-flex;align-items:center;}div[data-testid='stExpander'] summary .material-symbols-rounded{display:inline-flex !important;}div[data-testid='stExpander'] summary p{display:inline !important;margin:0 !important;}</style>"
    )
    st.markdown(css, unsafe_allow_html=True)

def _sort_items(items, sort_by):
    items = list(items)
    if sort_by == "По имени (А–Я)":
        return sorted(items, key=lambda s: str(s.get("name", "")).lower())
    if sort_by == "По роли":
        order = {"Танк": 1, "ДПС": 2, "Хилл": 3}
        return sorted(items, key=lambda s: (order.get(s.get("role", ""), 9), str(s.get("name", "")).lower()))
    if sort_by == "По HP (больше)":
        return sorted(items, key=lambda s: (-int(s.get("hp", 0) or 0), str(s.get("name", "")).lower()))
    if sort_by == "По готовности карт":
        return sorted(items, key=lambda s: (-_cards_info(s)[2], str(s.get("name", "")).lower()))
    if sort_by == "С данными сверху":
        return sorted(items, key=lambda s: (not _has_data(s), str(s.get("name", "")).lower()))
    return items

def _filter_items(items, query="", role_filter="Все", data_filter="Все", only_owned=False, prefix=""):
    out = []
    q = (query or "").strip().lower()
    for i, s in enumerate(items):
        if role_filter != "Все" and s.get("role", "—") != role_filter:
            continue
        hd = _has_data(s)
        if data_filter == "С данными" and not hd:
            continue
        if data_filter == "Без данных" and hd:
            continue
        if q:
            hay = " ".join(str(s.get(k, "")) for k in ("name", "hero", "ability")).lower()
            if q not in hay:
                continue
        if only_owned:
            key = f"{prefix}_owned_{i}"
            if not st.session_state.get(key, True):
                continue
        out.append(s)
    return out

def _open_hero_modal(hero):
    """Открывает модалку с деталями персонажа."""
    name = hero.get("name", "—")
    role = hero.get("role", "—")
    accent, accent2, role_icon = _role_colors(role)

    @st.dialog(f"{role_icon} {name}")
    def _modal():
        st.markdown(
            f"<div style='font-size:20px;font-weight:700;color:#f5f3ff;'>{_esc(name)}</div>"
            f"<div style='color:#a9a3c2;margin-bottom:8px;'>Герой: {_esc(hero.get('hero', '—'))}</div>",
            unsafe_allow_html=True,
        )
        pills = []
        if role and role != "—":
            pills.append(f"{role_icon} {_esc(role)}")
        if hero.get("difficulty"):
            pills.append(_esc(hero.get("difficulty")))
        if hero.get("hp") is not None:
            pills.append(f"❤ {_esc(hero.get('hp'))}")
        if hero.get("move") is not None:
            pills.append(f"👟 {_esc(hero.get('move'))}")
        if hero.get("attack_type"):
            pills.append(f"⚔ {_esc(hero.get('attack_type'))}")
        done, total, pct = _cards_info(hero)
        pills.append(f"🃏 {done}/{total} · {pct}%")
        if pills:
            st.markdown(
                " ".join(f"<span class='um-pill' style='border-color:{accent}; color:{accent2};'>{p}</span>" for p in pills),
                unsafe_allow_html=True,
            )
        if hero.get("ability") and hero.get("ability") != "—":
            st.markdown(
                f"<div class='um-ability' style='margin-top:12px;'>"
                f"<span class='um-ability-label'>Способности</span>"
                f"<div class='um-ability-text'>{_esc(hero.get('ability'))}</div>"
                f"</div>",
                unsafe_allow_html=True,
            )
        minions = hero.get("minions")
        if isinstance(minions, dict) and minions.get("name"):
            st.markdown(
                f"<div class='um-ability'>"
                f"<span class='um-ability-label'>Минионы</span>"
                f"<div class='um-ability-text'>👥 {_esc(minions.get('name'))} ×{_esc(minions.get('count', ''))}</div>"
                f"</div>",
                unsafe_allow_html=True,
            )
        if st.button("Закрыть", key="um_modal_close"):
            st.rerun()

    _modal()

def _render_cards(items, prefix, custom=False, show_checkbox=True):
    if not items:
        st.info("Ничего не найдено.")
        return []
    cols = st.columns(3, gap="medium")
    owned = []
    for i, s in enumerate(items):
        with cols[i % 3]:
            st.markdown(_hero_card_html(s, custom=custom, idx=i, prefix=prefix), unsafe_allow_html=True)
            c1, c2 = st.columns([1, 1])
            with c1:
                if st.button("Открыть", key=f"{prefix}_open_{i}"):
                    _open_hero_modal(s)
            with c2:
                key = f"{prefix}_owned_{i}"
                if show_checkbox:
                    st.checkbox("Владею / взял на игру", key=key, value=True)
                owned.append((s, key))
    return owned

def render_unmatched_tab(rules_text=None):
    _inject_card_css()
    st.header("⚔️ Unmatched")

    # Сброс застрявшего героя виртуального стола
    if st.session_state.get("vd_open_hero"):
        valid_names = {s.get("name") for s in st.session_state.get("custom_sets", [])}
        if st.session_state["vd_open_hero"] not in valid_names:
            st.session_state.pop("vd_open_hero", None)


    vd_hero = st.session_state.get("vd_open_hero")
    if vd_hero:
        if st.button("← Назад к списку персонажей", key="vd_back_btn"):
            st.session_state.pop("vd_open_hero", None)
            st.rerun()
        hero_data = next((s for s in st.session_state.get("custom_sets", []) if s.get("name") == vd_hero), None)
        hp_default = (hero_data or {}).get("hp", 20)
        minions = (hero_data or {}).get("minions")
        render_virtual_deck(vd_hero, hp_default=hp_default, minions=minions)
        return




    if "unmatched_hp" not in st.session_state:
        st.session_state["unmatched_hp"] = 20
    if "unmatched_deck" not in st.session_state:
        st.session_state["unmatched_deck"] = 30
    if "show_unmatched_rules" not in st.session_state:
        st.session_state["show_unmatched_rules"] = False
    if "custom_sets" not in st.session_state:
        st.session_state["custom_sets"] = load_custom_sets()

    custom_sets = st.session_state["custom_sets"]

    n_total = len(custom_sets)
    n_ready = sum(1 for s in custom_sets if _has_data(s))
    n_empty = n_total - n_ready
    st.caption(f"Мои персонажи: готово **{n_ready}**, без паспорта **{n_empty}** (всего {n_total})")

    # --- Быстрый вход в виртуальную колоду ---
    _ready_custom = [s.get("name") for s in custom_sets if _has_data(s)]
    if _ready_custom:
        _vd_col1, _vd_col2 = st.columns([3, 1])
        with _vd_col1:
            _vd_pick = st.selectbox("🃏 Виртуальная колода: выбери героя", ["—"] + _ready_custom, key="vd_quick_select")
        with _vd_col2:
            st.write("")
            if st.button("Открыть стол", key="vd_quick_open") and _vd_pick != "—":
                st.session_state["vd_open_hero"] = _vd_pick
                st.rerun()

    mode = st.radio(
        "Показать:",
        ["Официальные наборы", "Мои персонажи", "Все"],
        horizontal=True,
        key="unmatched_mode",
    )

    c1, c2, c3, c4 = st.columns([2, 1.3, 1.3, 1.6])
    with c1:
        query = st.text_input("🔍 Поиск", placeholder="Имя, герой, способность...", key="unmatched_search")
    with c2:
        role_filter = st.selectbox("Роль", ["Все", "Танк", "ДПС", "Хилл", "—"], key="unmatched_role_filter")
    with c3:
        data_filter = st.selectbox("Данные", ["Все", "С данными", "Без данных"], key="unmatched_data_filter")
    with c4:
        sort_by = st.selectbox(
            "Сортировка",
            ["С данными сверху", "По имени (А–Я)", "По роли", "По HP (больше)", "По готовности карт"],
            key="unmatched_sort",
        )
    only_owned = st.checkbox("Только мои (отмеченные)", key="unmatched_only_owned")

    rendered = []

    def _show_block(block_items, prefix, custom_flag):
        filtered = _filter_items(block_items, query, role_filter, data_filter if custom_flag else "Все", only_owned, prefix)
        filtered = _sort_items(filtered, sort_by)
        rendered.extend(_render_cards(filtered, prefix, custom=custom_flag) or [])

    if mode == "Официальные наборы":
        _show_block(OFFICIAL_SETS, "unmatched_official", False)
    elif mode == "Мои персонажи":
        _show_block(custom_sets, "unmatched_custom", True)
    else:
        st.subheader("Официальные наборы")
        _show_block(OFFICIAL_SETS, "unmatched_official", False)
        st.subheader("Мои персонажи")
        _show_block(custom_sets, "unmatched_custom", True)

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
                hp = st.number_input("HP", min_value=1, max_value=40, value=20, step=1, key="hero_hp")
                move = st.number_input("Скорость", min_value=1, max_value=5, value=2, step=1, key="hero_move")
            with c3:
                attack_type = st.selectbox("Атака", ["Ближняя", "Дальняя"], key="hero_attack")
                cards_done = st.number_input("Готово карт", min_value=0, max_value=60, value=30, step=1, key="hero_cards_done")
                cards_total = st.number_input("Всего карт", min_value=1, max_value=60, value=30, step=1, key="hero_cards_total")
            ability = st.text_area("Способности", key="hero_ability", height=80)
            submitted = st.form_submit_button("Добавить / обновить")
            if submitted and name.strip():
                ability_clean = ability.strip()
                new_entry = {
                    "name": name.strip(),
                    "hero": hero.strip() or name.strip(),
                    "role": role,
                    "difficulty": difficulty,
                    "ability": ability_clean or "—",
                    "cards_done": int(cards_done),
                    "cards_total": int(cards_total),
                    "hp": int(hp),
                    "move": int(move),
                    "attack_type": attack_type,
                    "has_data": bool(ability_clean and ability_clean != "—"),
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

    if st.button("📖 Правила Unmatched", key="um_rules_toggle"):
        st.session_state["show_unmatched_rules"] = not st.session_state["show_unmatched_rules"]

    if st.session_state.get("show_unmatched_rules"):
        with st.expander("Правила Unmatched", expanded=True):
            st.write(_format_rules(rules_text))
        if st.button("Скрыть правила", key="um_rules_hide"):
            st.session_state["show_unmatched_rules"] = False
            st.rerun()

    marked = [item for item, key in rendered if st.session_state.get(key, True)]

    if st.button("🎲 Случайный герой", key="um_random_hero"):
        if marked:
            pick = random.choice(marked)
            role = f" ({pick.get('role')})" if pick.get("role") and pick["role"] != "—" else ""
            st.success(f"Выпал: **{pick.get('name')}**{role} — {pick.get('hero')}")
        else:
            st.info("Отметь хотя бы один набор чекбоксом «Владею / взял на игру».")

    c1, c2 = st.columns(2)
    with c1:
        st.number_input("HP героя", 1, 40, key="unmatched_hp")
    with c2:
        st.number_input("Карт в колоде", 0, 60, key="unmatched_deck")