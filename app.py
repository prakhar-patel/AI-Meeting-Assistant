import streamlit as st
import time
from dotenv import load_dotenv
from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarizer import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
from core.rag_engine import build_rag_chain, ask_question

load_dotenv()

st.set_page_config(
    page_title="AI Meeting Assistant",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

for key, default in {
    "result": None,
    "chat_history": [],
    "processing": False,
    "pipeline_done": False,
    "pipeline_steps": {},
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

st.markdown('<div style="font-size:2.5rem;font-weight:800">AI Meeting Assistant</div>', unsafe_allow_html=True)
st.markdown('<div>Transcribe · Summarise · Chat with your meetings</div>', unsafe_allow_html=True)
st.markdown("---")

with st.sidebar:
    st.markdown('<div style="font-size:1.6rem;font-weight:800">🎬 AI Meeting Assistant</div>', unsafe_allow_html=True)
    st.markdown("Meeting Intelligence")
    st.markdown("---")

    source = st.text_input("YouTube URL or File Path", placeholder="https://youtube.com/watch?v=... or /path/to/file.mp4")
    language = st.selectbox("Language", ["english", "hinglish"], index=0)
    run_btn = st.button("⚡ Analyse", use_container_width=True)

if run_btn:
    if not source.strip():
        st.error("Please enter a YouTube URL or file path.")
    else:
        st.session_state.pipeline_done = False
        st.session_state.result = None
        st.session_state.chat_history = []
        st.session_state.pipeline_steps = {}

        progress_placeholder = st.empty()

        try:
            progress_placeholder.info("⚙️ Pipeline running…")

            chunks = process_input(source)
            transcript = transcribe_all(chunks, language)
            title = generate_title(transcript)
            summary = summarize(transcript)
            action_items = extract_action_items(transcript)
            decisions = extract_key_decisions(transcript)
            questions = extract_questions(transcript)
            rag_chain = build_rag_chain(transcript)

            st.session_state.result = {
                "title": title,
                "transcript": transcript,
                "summary": summary,
                "action_items": action_items,
                "key_decisions": decisions,
                "open_questions": questions,
                "rag_chain": rag_chain,
            }
            st.session_state.pipeline_done = True
            progress_placeholder.success("✅ Analysis complete!")
            time.sleep(0.5)
            progress_placeholder.empty()
            st.rerun()

        except Exception as e:
            progress_placeholder.error(f"❌ Error: {e}")

if st.session_state.result:
    r = st.session_state.result

    st.markdown(f"### 📌 {r['title']}")

    col1, col2 = st.columns([3, 2], gap="medium")
    with col1:
        st.markdown("#### 📋 Summary")
        st.markdown(r["summary"])

    with col2:
        with st.expander("📝 Full Transcript", expanded=False):
            st.text(r["transcript"])

    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown("#### ✅ Action Items")
        st.markdown(r["action_items"])
    with c2:
        st.markdown("#### 🔑 Key Decisions")
        st.markdown(r["key_decisions"])
    with c3:
        st.markdown("#### ❓ Open Questions")
        st.markdown(r["open_questions"])

    st.markdown("---")
    st.markdown("### 💬 Chat with your Meeting")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask anything about your meeting transcript")
    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.spinner("Thinking…"):
            answer = ask_question(r["rag_chain"], user_input)
        st.session_state.chat_history.append({"role": "assistant", "content": answer})
        st.rerun()

else:
    st.markdown("## Ready to Analyse")
    st.write("Paste a YouTube URL or local file path in the sidebar, choose your language, and click **Analyse**.")
