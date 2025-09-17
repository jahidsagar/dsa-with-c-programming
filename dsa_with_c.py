import streamlit as st
from content import content

st.set_page_config(page_title="DSA App")

# Sidebar selection
with st.sidebar:
    st.subheader("Data Structure & Algorithm")
    st.markdown("---")
    topic = st.radio("Select Topic", list(content.keys()))

# Main Content
st.title(topic)

# Load selected topic data
video_url = content[topic]["video"]
codes = content[topic]["codes"]

# Show video
st.video(video_url)

# Tabs for code
tabs = st.tabs(list(codes.keys()))
for i, lang in enumerate(codes.keys()):
    with tabs[i]:
        st.code(codes[lang], language=lang.lower(), line_numbers=True)