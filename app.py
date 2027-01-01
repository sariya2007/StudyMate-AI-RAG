
import os
import streamlit as st
from dotenv import load_dotenv, set_key
import rag

load_dotenv(rag.ROOT / ".env", override=True)

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

* { font-family: 'DM Sans', sans-serif; }

.stApp {
    background: #f6f7fc;
    color: #20243a;
}

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e9eaf2;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 25px 18px;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 5px 0 30px;
}

.brand-icon {
    background: linear-gradient(135deg,#8275ed,#5948c9);
    color: white;
    width: 43px;
    height: 43px;
    border-radius: 14px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 23px;
    font-weight: 800;
}

.brand-title {
    font-size: 19px;
    font-weight: 800;
    color: #24243d;
}

.brand-sub {
    color: #9295a9;
    font-size: 11px;
}

.side-heading {
    font-size: 10px;
    font-weight: 800;
    color: #a1a3b5;
    letter-spacing: 1.5px;
    margin: 15px 0 12px;
}

.pdf-card {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 11px;
    background: #fafaff;
    border: 1px solid #eeeef8;
    border-radius: 12px;
    margin-bottom: 8px;
}

.pdf-icon {
    background: #eeedff;
    color: #6859d7;
    padding: 9px;
    border-radius: 9px;
}

.pdf-name {
    font-size: 12px;
    font-weight: 700;
    color: #42445e;
}

.pdf-type {
    font-size: 10px;
    color: #a0a1b3;
    margin-top: 3px;
}

.main {
    max-width: 1050px;
    margin: auto;
    padding: 20px 25px 45px;
}

.hero {
    background: linear-gradient(120deg,#28264f,#5144a4,#8173e8);
    padding: 42px;
    border-radius: 24px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 12px 30px rgba(75,65,160,.15);
}

.hero-tag {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #dcd8ff;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin: 12px 0 8px;
}

.hero p {
    color: #e5e2ff;
    font-size: 14px;
    max-width: 600px;
}

.section-heading {
    font-size: 19px;
    font-weight: 800;
    color: #292b45;
    margin: 25px 0 14px;
}

.suggestion {
    background: white;
    border: 1px solid #e9e9f3;
    border-radius: 15px;
    padding: 16px;
    min-height: 90px;
}

.suggestion small {
    color: #8173dc;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.suggestion p {
    color: #41445f;
    font-size: 13px;
    font-weight: 600;
    margin-top: 8px;
}

[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #e9eaf2;
    border-radius: 17px;
    padding: 16px;
    margin: 12px 0;
    box-shadow: 0 4px 15px rgba(40,40,80,.035);
}

[data-testid="stChatInput"] {
    background: white;
    border: 1px solid #dedfee;
    border-radius: 16px;
}

.stButton button {
    border-radius: 11px;
    font-weight: 600;
    border: 1px solid #e5e5f0;
    background: white;
    color: #514a83;
}

.stButton button:hover {
    border-color: #8173dc;
    color: #6555cf;
}

.stButton button[kind="primary"] {
    background: #6658d3;
    color: white;
    border: none;
}

[data-testid="stExpander"] {
    border: 1px solid #e8e8f2;
    border-radius: 13px;
    background: white;
}

.footer {
    text-align: center;
    color: #a1a2b3;
    font-size: 11px;
    padding: 30px 0 10px;
}

@media(max-width:700px) {
    .hero { padding: 25px; }
    .hero h1 { font-size: 27px; }
    .main { padding: 10px; }
}
</style>
""", unsafe_allow_html=True)


def show_message(message):
    with st.chat_message(message["role"]):
        st.markdown(message["text"])

        if message.get("hits"):
            with st.expander("View reference passages"):
                for i, hit in enumerate(message["hits"], 1):
                    st.markdown(
                        f"**Source {i}: {hit['file']}**"
                    )
                    st.caption(
                        f"Page {hit['page']} | Relevance: {hit['score']:.2f}"
                    )
                    st.write(hit["text"])


# Sidebar
pdf_files = sorted(rag.DATA.glob("*.pdf"))

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-icon">✦</div>
        <div>
            <div class="brand-title">StudyMate AI</div>
            <div class="brand-sub">Your intelligent study partner</div>
        </div>
    </div>

    <div class="side-heading">YOUR KNOWLEDGE LIBRARY</div>
    """, unsafe_allow_html=True)

    if pdf_files:
        for pdf in pdf_files:
            st.markdown(f"""
            <div class="pdf-card">
                <div class="pdf-icon">▤</div>
                <div>
                    <div class="pdf-name">{pdf.stem.replace('_', ' ')}</div>
                    <div class="pdf-type">PDF study chapter</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.warning("No chapter PDFs found.")

    st.markdown(
        '<div class="side-heading">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    if st.button("＋  New conversation", use_container_width=True):
        st.session_state.chat = []
        st.rerun()

    with st.expander("Settings"):
        source_count = st.slider(
            "Reference passages per answer",
            2, 8, 4
        )

        new_key = st.text_input(
            "Replace xAI API key",
            type="password",
            placeholder="Enter new API key"
        )

        if st.button("Save API key"):
            if new_key.strip():
                set_key(
                    str(rag.ROOT / ".env"),
                    "XAI_API_KEY",
                    new_key.strip()
                )
                os.environ["XAI_API_KEY"] = new_key.strip()
                st.success("API key saved.")
                st.rerun()
            else:
                st.warning("Enter an API key first.")

    st.markdown("""
    <div class="side-heading">PRIVACY</div>
    <p style="font-size:11px;color:#9699aa;line-height:1.6">
    Your API key stays in your local environment file.
    Never share your .env file publicly.
    </p>
    """, unsafe_allow_html=True)


# Main page
key = os.getenv("XAI_API_KEY", "").strip()

st.markdown('<div class="main">', unsafe_allow_html=True)

st.markdown("""
<div style="display:flex;justify-content:space-between;
align-items:center;margin-bottom:20px">
    <span style="color:#8276d9;font-size:11px;
    font-weight:800;letter-spacing:1.5px">
    AI LEARNING WORKSPACE
    </span>
    <span style="background:#e9f8f0;color:#32865b;
    padding:7px 13px;border-radius:30px;font-size:11px">
    ● Study mode
    </span>
</div>

<div class="hero">
    <div class="hero-tag">WELCOME TO YOUR LEARNING SPACE</div>
    <h1>Learn Smarter.<br>Understand Better.</h1>
    <p>
    Ask questions from your study chapters and receive
    clear AI-powered answers with relevant source references.
    </p>
</div>
""", unsafe_allow_html=True)


# API key setup
if not key:
    st.markdown('<div class="section-heading">Connect your AI assistant</div>',
                unsafe_allow_html=True)

    st.info("Enter your xAI API key to activate the study assistant.")

    first_key = st.text_input(
        "xAI API key",
        type="password",
        placeholder="Paste your API key"
    )

    if st.button("Activate StudyMate AI", type="primary"):
        if first_key.strip():
            set_key(
                str(rag.ROOT / ".env"),
                "XAI_API_KEY",
                first_key.strip()
            )
            os.environ["XAI_API_KEY"] = first_key.strip()
            st.rerun()
        else:
            st.warning("Please enter your API key.")

    st.stop()


# Build / load index
try:
    with st.spinner(
        "Preparing your study library. First setup may take a few minutes..."
    ):
        chunks, vectors = rag.load_index()

except Exception as error:
    st.error(f"Search index error: {error}")
    st.stop()


st.caption(
    f"{len(pdf_files)} PDF documents available in your study library"
)

chat = st.session_state.setdefault("chat", [])

selected_question = None

if not chat:
    st.markdown(
        '<div class="section-heading">Start exploring your chapters</div>',
        unsafe_allow_html=True
    )

    examples = [
        ("CONCEPTS", "What is overfitting?"),
        ("RAG TECHNOLOGY", "How does retrieval augmented generation work?"),
        ("DEEP LEARNING", "Explain backpropagation.")
    ]

    columns = st.columns(3)

    for column, (label, question) in zip(columns, examples):
        with column:
            st.markdown(f"""
            <div class="suggestion">
                <small>{label}</small>
                <p>{question}</p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("Ask question", key=label, use_container_width=True):
                selected_question = question


for message in chat:
    show_message(message)


question = st.chat_input("Ask anything from your study chapters...")
question = question or selected_question

if question:

    user_message = {
        "role": "user",
        "text": question
    }

    chat.append(user_message)
    show_message(user_message)

    try:
        with st.spinner("Searching your chapters and generating an answer..."):

            hits = rag.retrieve(
                question,
                chunks,
                vectors,
                source_count if "source_count" in locals() else 4
            )

            response = rag.answer(
                question,
                hits,
                key
            )

        assistant_message = {
            "role": "assistant",
            "text": response,
            "hits": hits
        }

        chat.append(assistant_message)
        show_message(assistant_message)

    except Exception as error:
        st.error(f"Unable to generate answer: {error}")


st.markdown("""
<div class="footer">
    StudyMate AI · Powered by Retrieval-Augmented Generation
</div>
</div>
""", unsafe_allow_html=True)
