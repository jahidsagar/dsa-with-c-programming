import streamlit as st
from content import content

import base64

def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

st.set_page_config(page_title="DSA App")

# Sidebar selection
with st.sidebar:
    # Inject custom CSS for centering and rounding
    encoded_image = get_base64_image("images/logo.png")
    st.markdown(f"""
    <style>
    .sidebar-logo-container {{
        display: flex;
        flex-direction: column;
        align-items: center;
        margin-top: 20px;
        margin-bottom: 10px;
    }}
    .sidebar-logo {{
        width: 120px;
        height: 120px;
        border-radius: 50%;
        object-fit: cover;
        border: 2px solid #eee;
        box-shadow: 0 2px 6px rgba(0,0,0,0.15);
        margin-bottom: 10px;
    }}
    .brand-text {{
        text-align: center;
        font-size: 20px;
        font-weight: bold;
        color: #333;
        margin-bottom: 5px;
    }}
    .subtitle-text {{
        text-align: center;
        font-size: 14px;
        color: #888;
    }}
    </style>

    <div class="sidebar-logo-container">
        <img src="data:image/png;base64,{encoded_image}" class="sidebar-logo">
        <div class="brand-text">Unearth Academy</div>
        <div class="subtitle-text">Learn DSA with C</div>
    </div>
    """, unsafe_allow_html=True)
    # social icons to follow and subscribe
    st.markdown("### 📢 Follow Us")

    st.markdown("""
[![YouTube](https://img.shields.io/badge/YouTube-Subscribe-red?style=for-the-badge&logo=youtube)](https://www.youtube.com/@UnearthAcademy)

[![Facebook](https://img.shields.io/badge/Facebook-Follow-1877F2?style=for-the-badge&logo=facebook&logoColor=white)](https://facebook.com/unearthacademy)
""", unsafe_allow_html=True)
    st.markdown("---")
    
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

