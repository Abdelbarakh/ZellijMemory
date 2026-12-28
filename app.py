"""Retro-inspired responsive memory workbench; all data is session-local."""
from pathlib import Path

import streamlit as st

from src.models import CATEGORIES, Match
from src.ranking import MODES
from src.service import MemoryService

ROOT = Path(__file__).parent
st.set_page_config(
    page_title="ZellijMemory | Recall workbench",
    page_icon=str(ROOT / "assets" / "logo.png"),
    layout="wide",
)
st.markdown("""
<style>
.block-container{max-width:1180px;padding-top:1.75rem;padding-bottom:3rem}
[data-testid="stImage"] img{image-rendering:pixelated}
h1,h2,h3{letter-spacing:-.03em}
.st-key-memorydesk,.st-key-recall{
    border:2px solid currentColor!important;
    box-shadow:4px 4px 0 color-mix(in srgb,currentColor 22%,transparent);
}
.st-key-memorydesk [data-testid="stHeading"],
.st-key-recall [data-testid="stHeading"]{letter-spacing:.015em}
[data-testid="stText"]{white-space:pre-wrap;overflow-wrap:anywhere}
.st-key-metrics [data-testid="stMetric"]{min-width:0}
@media(max-width:640px){
    .block-container{padding-top:1.5rem}
    .st-key-metrics [data-testid="stHorizontalBlock"]{flex-wrap:nowrap;gap:.45rem}
    .st-key-metrics [data-testid="stColumn"]{min-width:0!important;flex:1 1 0;width:0!important}
    .st-key-metrics [data-testid="stMetric"]{padding:.5rem;min-width:0}
    .st-key-metrics [data-testid="stMetricValue"]{font-size:1.35rem}
}
</style>
""", unsafe_allow_html=True)

if "mem_service" not in st.session_state:
    st.session_state.mem_service = MemoryService()
service = st.session_state.mem_service


def invalidate() -> None:
    st.session_state.pop("matches", None)


def notice(message: str) -> None:
    st.session_state.mem_notice = message


def display_match(match: Match, position: int) -> None:
    with st.container(border=True):
        st.text(f"{position:02d} / {match.memory.title}")
        st.caption(
            f"{match.memory.category} · {match.memory.created_at:%Y-%m-%d UTC} · score {match.score:.3f}"
        )
        st.text(match.memory.content)
        st.progress(match.similarity, text=f"TF-IDF cosine · {match.similarity:.3f}")
        st.progress(match.recency, text=f"Recency · {match.recency:.3f}")
        if match.terms:
            st.caption("Matched terms")
            st.text(", ".join(match.terms))


with st.container(horizontal=True, vertical_alignment="center"):
    st.image(str(ROOT / "assets" / "logo.png"), width=84)
    with st.container(width="stretch"):
        st.title("ZellijMemory")
        st.caption("A local recall workbench for agent memories.")

st.caption("Session-only storage · No external model APIs · Do not enter confidential data in public deployments.")
if message := st.session_state.pop("mem_notice", None):
    st.success(message)

records = service.browse()
with st.container(key="metrics"):
    for column, label, value in zip(
        st.columns(3),
        ("Memories", "Categories", "Characters"),
        (len(records), len({record.category for record in records}), sum(len(record.content) for record in records)),
    ):
        column.metric(label, value, border=True)

left, right = st.columns([5, 6], gap="medium")
with left, st.container(border=True, key="memorydesk"):
    st.subheader("▦  Memory desk")
    if st.button("Load demo memories", width="stretch"):
        try:
            added = service.seed_demo()
            invalidate()
            notice(f"Added {added} synthetic memories.")
            st.rerun()
        except ValueError as exc:
            st.warning(str(exc))
    with st.form("add_memory", clear_on_submit=True):
        title = st.text_input("Memory title", max_chars=100, placeholder="Decision, task or fact")
        body = st.text_area("Memory content", max_chars=2000, height=116,
                            placeholder="What should an agent remember?")
        category = st.selectbox("Memory category", CATEGORIES)
        if st.form_submit_button("Save memory", type="primary", width="stretch"):
            try:
                service.add(title, body, category)
                invalidate()
                notice("Memory saved.")
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
    with st.expander("Browse and manage memories"):
        browse_category = st.selectbox("Browse category", ("All", *CATEGORIES))
        visible = service.browse(browse_category)
        st.caption(f"{len(visible)} records · newest first")
        if not visible:
            st.info("Save a memory or load the synthetic collection to get started.")
        page_count = max(1, (len(visible) + 11) // 12)
        page_number = st.selectbox("Memory page", range(1, page_count + 1)) if page_count > 1 else 1
        offset = (page_number - 1) * 12
        for memory in visible[offset:offset + 12]:
            with st.container(border=True):
                st.text(memory.title)
                st.caption(f"{memory.category} · {memory.created_at:%Y-%m-%d UTC}")
                with st.expander("Read memory"):
                    st.text(memory.content)
                    if st.button("Delete memory", key=f"delete_{memory.id}"):
                        service.repository.delete(memory.id)
                        invalidate()
                        notice("Memory deleted.")
                        st.rerun()
        if page_count > 1:
            st.caption(f"Page {page_number} of {page_count}")
        confirm = st.checkbox("Confirm clear all session memories")
        if st.button("Clear all", disabled=not confirm, width="stretch"):
            service.repository.clear()
            invalidate()
            notice("Session memories cleared.")
            st.rerun()

with right, st.container(border=True, key="recall"):
    st.subheader("⌕  Recall")
    st.caption("Find relevant memories with explainable TF-IDF and recency ranking.")
    with st.form("recall_form"):
        query = st.text_input("Search memories", max_chars=500, placeholder="e.g. inspection")
        mode = st.selectbox("Ranking model", MODES)
        search_category = st.selectbox("Search category", ("All", *CATEGORIES))
        query_weight = st.slider("Hybrid text weight (%)", 0, 100, 75, step=5,
                                 help="Used in Hybrid mode only. Remaining weight is recency.")
        limit = st.select_slider("Maximum results", options=[3, 5, 10, 20], value=5)
        if st.form_submit_button("Retrieve memories", type="primary", width="stretch"):
            try:
                results, latency = service.search(query, mode, search_category, limit, query_weight / 100)
                st.session_state.matches = (results, latency, mode)
            except ValueError as exc:
                invalidate()
                st.error(str(exc))
    if "matches" in st.session_state:
        matches, elapsed, mode_used = st.session_state.matches
        st.caption(f"{len(matches)} matches · {elapsed:.2f} ms · {mode_used}")
        if not matches:
            st.info("No matching memories. Try another word or choose Recency ranking.")
        for index, match in enumerate(matches, start=1):
            display_match(match, index)
    else:
        st.caption("Your ranked results and contributing terms appear here.")
    with st.expander("How retrieval works"):
        st.write(
            "TF-IDF measures term overlap using cosine similarity. Recency decays with a "
            "30-day half-life. Hybrid combines those values using the slider. TF-IDF and Hybrid "
            "exclude memories without term overlap, even when recency is high. Recency alone "
            "ignores the query. These are ranking scores, not confidence probabilities."
        )
