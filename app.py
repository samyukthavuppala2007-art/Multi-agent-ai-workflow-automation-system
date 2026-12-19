import os

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
backend_url = os.getenv("BACKEND_URL", "http://localhost:8000").rstrip("/")

st.set_page_config(page_title="Multi-Agent AI Workflow", page_icon="🤖")
st.title("Multi-Agent AI Workflow")
st.write(
    "Submit a request to coordinate the manager, research, content, and review agents."
)

prompt = st.text_area("What would you like the agents to work on?", height=160)

if st.button("Run workflow", type="primary", disabled=not prompt.strip()):
    try:
        with st.spinner("Agents are working..."):
            response = requests.post(
                f"{backend_url}/workflow",
                json={"prompt": prompt.strip()},
                timeout=180,
            )
            response.raise_for_status()
            result = response.json()

        st.subheader("Final answer")
        st.markdown(result["final_answer"])
        with st.expander("Workflow details"):
            st.markdown("**Manager plan**")
            st.write(result["plan"])
            st.markdown("**Research notes**")
            st.write(result["research"])
            st.markdown("**Content draft**")
            st.write(result["draft"])
    except requests.RequestException as error:
        st.error(f"Could not complete the workflow: {error}")
