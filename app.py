import asyncio
import streamlit as st
from agent import search_result

st.set_page_config(page_title="GROQ AI ASSISTANT", layout="wide")
st.title("GROQ AI ASSISTANT")

data = st.text_input("Ask a question about Groq AI:", key="query")

if st.button("Search"):
    if data.strip():
        with st.spinner("Searching..."):
            result = asyncio.run(search_result(data))
        st.success("Search completed")
        st.write(result)
    else:
        st.warning("Please enter a question before searching")