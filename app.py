import streamlit as st

st.set_page_config(page_title="Mini RAG Studio", page_icon="✦", layout="wide")

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 12% 0%, rgba(111, 92, 255, .18), transparent 38%),
            radial-gradient(ellipse at 90% 15%, rgba(53, 211, 186, .1), transparent 30%),
            #0b1020;
        color: #eef1ff;
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stAppViewContainer"] .main .block-container {
        max-width: 1080px;
        padding: 3rem 2rem 5rem;
    }
    .hero {
        animation: rise-in .65s cubic-bezier(.2, .75, .25, 1) both;
        background: linear-gradient(135deg, rgba(28, 37, 69, .94), rgba(17, 26, 47, .9));
        border: 1px solid rgba(164, 176, 234, .18);
        border-radius: 26px;
        box-shadow: 0 24px 70px rgba(0, 0, 0, .22);
        margin-bottom: 1.5rem;
        overflow: hidden;
        padding: 2rem;
        position: relative;
    }
    .hero::after {
        animation: drift 8s ease-in-out infinite alternate;
        background: radial-gradient(circle, rgba(111, 92, 255, .25), transparent 68%);
        border-radius: 50%;
        content: "";
        height: 18rem;
        position: absolute;
        right: -7rem;
        top: -10rem;
        width: 18rem;
    }
    .eyebrow {
        color: #7ce0cb;
        font-size: .75rem;
        font-weight: 700;
        letter-spacing: .16em;
        text-transform: uppercase;
    }
    .hero h1 {
        color: #f4f5ff;
        font-size: clamp(2.4rem, 6vw, 4rem);
        letter-spacing: -.055em;
        line-height: 1.04;
        margin: .8rem 0;
    }
    .hero p { color: #aeb9d6; margin: 0; }
    [data-testid="stVerticalBlockBorderWrapper"] {
        animation: rise-in .55s .12s both;
        background: rgba(18, 27, 49, .86);
        border: 1px solid rgba(164, 176, 234, .14);
        border-radius: 20px;
        padding: 1.4rem;
        transition: border-color .2s ease, transform .2s ease;
    }
    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(124, 224, 203, .45);
        transform: translateY(-2px);
    }
    @keyframes rise-in {
        from { opacity: 0; transform: translateY(14px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes drift {
        from { transform: translate(-8px, 8px) scale(.94); }
        to { transform: translate(10px, -6px) scale(1.06); }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: .01ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: .01ms !important;
        }
    }
    </style>
    <div class="hero">
        <div class="eyebrow">Document intelligence · Mini RAG</div>
        <h1>Find the signal<br>in your documents.</h1>
        <p>A focused workspace for retrieval, context, and grounded answers.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1.05, 0.95], gap="large")
with left:
    with st.container(border=True):
        st.subheader("01  Add a document")
        st.file_uploader("Choose a PDF to prepare for retrieval", type=["pdf"])
        st.caption("PDF indexing and answering remain in the project notebook.")

with right:
    with st.container(border=True):
        st.subheader("02  Ask your question")
        st.text_area("Question", placeholder="What is the key idea in this document?", height=140)
        st.button("Ask the document", disabled=True, use_container_width=True)
        st.caption("Connect the notebook pipeline to enable answers in this preview.")

st.info("Interface preview · This screen is visual only; use the notebook for the working RAG pipeline.")
