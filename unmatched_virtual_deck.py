# unmatched_virtual_deck.py
# иртуальный стол для кастомных персонажей Unmatched (Marvel Rivals):
# колода, рука, сброс, розыгрыш карт, HP и минионы.
import json
import random
from pathlib import Path
import streamlit as st
import html as _html

DECKS_FILE = Path(__file__).parent / "unmatched_decks.json"

def _esc(x):
    return _html.escape(str(x if x is not None else ""))

def load_decks():
    if DECKS_FILE.exists():
        try:
            return json.loads(DECKS_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}

def save_decks(decks):
    DECKS_FILE.write_text(json.dumps(decks, ensure_ascii=False, indent=2), encoding="utf-8")

def _generate_default_deck(hero_name):
    """енерирует базовую колоду из 30 карт, если для героя нет кастомной."""
    cards = []
    # 12 атак
    attack_vals = [5, 4, 4, 3, 3, 3, 2, 2, 2, 1, 1, 1]
    for i, v in enumerate(attack_vals, 1):
        cards.append({
            "id": f"{hero_name}_atk_{i}",
            "name": f"така {v}",
            "type": "така",
            "value": v,
            "text": f"анесите {v} урона. (аглушка - замени на реальную карту)",
        })
    # 10 защит
    def_vals = [5, 4, 4, 3, 3, 3, 2, 2, 1, 1]
    for i, v in enumerate(def_vals, 1):
        cards.append({
            "id": f"{hero_name}_def_{i}",
            "name": f"ащита {v}",
            "type": "ащита",
            "value": v,
            "text": f"ащита {v}. (аглушка - замени на реальную карту)",
        })
    # 4 универсальных
    uni_vals = [4, 3, 3, 2]
    for i, v in enumerate(uni_vals, 1):
        cards.append({
            "id": f"{hero_name}_uni_{i}",
            "name": f"ниверсальная {v}",
            "type": "ниверсальная",
            "value": v,
            "text": f"ожно использовать как атаку или защиту ({v}). (аглушка)",
        })
    # 4 схемы
    for i in range(1, 5):
        cards.append({
            "id": f"{hero_name}_sch_{i}",
            "name": f"Схема {i}",
            "type": "Схема",
            "value": 0,
            "text": "собое действие героя. (аглушка - замени на реальную карту)",
        })
    return cards

def _init_session(hero_name, deck_cards):
    key = f"vd_{hero_name}"
    if key in st.session_state:
        return st.session_state[key]
    deck = list(deck_cards)
    random.shuffle(deck)
    state = {
        "deck": deck,
        "hand": [],
        "discard": [],
        "hp": int(hp_default or 20),
        "minions": [],
    }
    st.session_state[key] = state
    return state

def _card_html(card, index, prefix, in_hand=True):
    ctype = card.get("type", "-")
    val = card.get("value", 0)
    color_map = {
        "така": ("#ef476f", "#ffb3c6", "⚔"),
        "ащита": ("#4ea8de", "#a9def9", "🛡"),
        "ниверсальная": ("#ffb703", "#ffe066", "🔀"),
        "Схема": ("#c77dff", "#e0aaff", "🌀"),
    }
    col, col2, icon = color_map.get(ctype, ("#7b2cbf", "#e0aaff", "🃏"))
    return (
        f'<div class="vd-card" style="--vd-accent:{col}; --vd-accent2:{col2};">'
        f'<div class="vd-card-top"><span class="vd-type">{icon} {_esc(ctype)}</span>'
        f'<span class="vd-value">{_esc(val) if val else "-"}</span></div>'
        f'<div class="vd-name">{_esc(card.get("name", "-"))}</div>'
        f'<div class="vd-text">{_esc(card.get("text", ""))}</div>'
        f'</div>'
    )

def _inject_css():
    st.markdown(
        """
        <style>
.vd-card, .vd-card * { overflow: visible !important; }.vd-card { padding-left: 14px !important; }div[data-testid='stExpander'] summary { display:flex !important; align-items:center !important; gap:8px !important; }div[data-testid='stExpander'] summary div[data-testid='stExpanderToggleIcon'] { display:inline-flex !important; }div[data-testid='stExpander'] summary .material-symbols-rounded { display:none !important; }div[data-testid='stExpander'] summary p { display:inline !important; margin:0 !important; }
        .vd-card{position:relative;border-radius:14px;padding:10px 12px;margin-bottom:8px;
          background:linear-gradient(160deg, rgba(255,255,255,.06), rgba(255,255,255,.015));
          border:1px solid rgba(255,255,255,.10);box-shadow:0 6px 16px rgba(0,0,0,.30);}
        .vd-card-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:4px;}
        .vd-type{font-size:11px;font-weight:700;color:var(--vd-accent2);text-transform:uppercase;letter-spacing:.6px;}
        .vd-value{font-size:18px;font-weight:800;color:var(--vd-accent);}
        .vd-name{font-size:14px;font-weight:700;color:#f5f3ff;margin-bottom:2px;}
        .vd-text{font-size:12px;color:#c8c2e0;line-height:1.3;}
        </style>
        """,
        unsafe_allow_html=True,
    )

def render_virtual_deck(hero_name, hp_default=20, minions=None):
    _inject_css()
    decks = load_decks()
    hero_deck = decks.get(hero_name)
    if not hero_deck:
        hero_deck = _generate_default_deck(hero_name)
        decks[hero_name] = hero_deck
        save_decks(decks)

    state = _init_session(hero_name, hero_deck)
    if "hp" not in state or state["hp"] in (None, 0):
        state["hp"] = int(hp_default or 20)
    if minions and not state.get("minions"):
        state["minions"] = [
            {"name": m.get("name", "инион"), "count": int(m.get("count", 1) or 1)}
            for m in ([minions] if isinstance(minions, dict) else [])
        ]

    st.subheader(f"🃏 иртуальная колода - {hero_name}")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("олода", len(state["deck"]))
    c2.metric("ука", len(state["hand"]))
    c3.metric("Сброс", len(state["discard"]))
    c4.metric("HP", state["hp"])

    b1, b2, b3, b4 = st.columns(4)
    with b1:
        if st.button("🃏 обрать 1", key=f"vd_draw1_{hero_name}"):
            if state["deck"]:
                state["hand"].append(state["deck"].pop())
                st.rerun()
            else:
                st.info("олода пуста - перемешай сброс.")
    with b2:
        if st.button("🖐 обрать до 5", key=f"vd_draw5_{hero_name}"):
            while len(state["hand"]) < 5 and state["deck"]:
                state["hand"].append(state["deck"].pop())
            st.rerun()
    with b3:
        if st.button("♻️ еремешать сброс в колоду", key=f"vd_shuffle_{hero_name}"):
            if state["discard"]:
                state["deck"].extend(state["discard"])
                state["discard"] = []
                random.shuffle(state["deck"])
                st.rerun()
            else:
                st.info("Сброс пуст.")
    with b4:
        if st.button("🔄 Сбросить руку", key=f"vd_discard_hand_{hero_name}"):
            state["discard"].extend(state["hand"])
            state["hand"] = []
            st.rerun()

    st.markdown("#### ука")
    if not state["hand"]:
        st.info("ука пуста. ажми «обрать 1» или «обрать до 5».")
    else:
        cols = st.columns(3)
        for i, card in enumerate(list(state["hand"])):
            with cols[i % 3]:
                st.markdown(_card_html(card, i, hero_name), unsafe_allow_html=True)
                if st.button("азыграть", key=f"vd_play_{hero_name}_{i}"):
                    played = state["hand"].pop(i)
                    state["discard"].append(played)
                    st.rerun()

    st.markdown("#### HP и минионы")
    hc1, hc2 = st.columns([1, 1])
    with hc1:
        st.number_input("HP героя", 1, 40, key=f"vd_hp_{hero_name}", value=int(state["hp"]), step=1)
        state["hp"] = int(st.session_state[f"vd_hp_{hero_name}"])
    with hc2:
        if state.get("minions"):
            for i, m in enumerate(state["minions"]):
                st.number_input(
                    f"{m['name']}",
                    0,
                    max(1, m["count"]),
                    key=f"vd_minion_{hero_name}_{i}",
                    value=int(m["count"]),
                    step=1,
                )
                state["minions"][i]["count"] = int(st.session_state[f"vd_minion_{hero_name}_{i}"])

    with st.expander("📜 Сброс (последние сыгранные)", expanded=False):
        if not state["discard"]:
            st.write("ока пусто.")
        else:
            for card in reversed(state["discard"][-10:]):
                st.write(f"• **{card.get('name')}** ({card.get('type')}, {card.get('value')}) - {card.get('text')}")