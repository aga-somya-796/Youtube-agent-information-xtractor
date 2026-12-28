
import streamlit as st

from youtube import build_youtube_agent

st.set_page_config(
    page_title="Youtube Video Analyzer",
    layout="centered"
)

st.title("▶️ AI Youtube Video Analyzer")

@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent = get_agent()

# input box
video_url = st.text_input("Enter your Youtube URL")

Button = st.button("Analyze Video", type="primary")

if Button:
    if video_url.strip():
        with st.spinner("Analyzing Video ......."):
            try:
                response = agent.run(
                    f"Analyze this video: {video_url}"
                )

                st.markdown("### Analysis Report of Video:")
                st.markdown(response.content)

            except Exception as e:
                st.error(f"Error analyzing video: {e}")
    else:
        st.warning("Please enter a YouTube URL first.")
