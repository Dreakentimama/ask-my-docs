from pathlib import Path
import streamlit as st
from search import load, search

st.set_page_config(page_title="Ask My Docs")
st.title("Ask My Docs")
folder = st.sidebar.text_input("Folder of .md files", "fixtures/docs")
passages = load(Path(__file__).parent / folder)
st.sidebar.write(f"{len(passages)} passages loaded")
question = st.text_input("Ask a question", "How many days of leave do I get?")
results = search(question, passages)
if not results:
    st.warning("Nothing in your files matches. No answer is better than a made-up one.")
for r in results:
    with st.container(border=True):
        st.markdown(f"{r['text']}")
        st.caption(f"📄 {r['file']}, line {r['line']} · score {r['score']}")
