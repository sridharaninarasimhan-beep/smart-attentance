import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Smart Attendance",
    page_icon="✅",
    layout="wide",
)

st.markdown("""
<style>
.stApp {
    background: #f3f7f8;
    color: #18323a;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #103d40, #17636a);
}

[data-testid="stSidebar"] * {
    color: white;
}

.block-container {
    padding-top: 2rem;
    max-width: 1450px;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e3ecec;
    padding: 18px;
    border-radius: 16px;
    box-shadow: 0 5px 18px rgba(20, 57, 64, 0.06);
}

div[data-testid="stDataFrame"] {
    background: white;
    border-radius: 14px;
}

.stButton button {
    background: #087f8c;
    color: white;
    border: 0;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ✅ Smart Attendance")
    st.caption("FACE RECOGNITION SYSTEM")
    page = st.radio(
        "MENU",
        ["Dashboard", "Attendance", "People", "Reports", "Settings"],
    )
    st.markdown("---")
    st.caption("● System ready")

st.title("Good morning 👋")
st.caption(f"Here’s today’s attendance overview · {date.today():%B %d, %Y}")

a, b, c, d = st.columns(4)
a.metric("Present today", "7", "+2")
b.metric("Registered people", "8")
c.metric("Late arrivals", "1")
d.metric("Attendance rate", "87.5%")

st.write("")

if page == "Dashboard":
    camera_col, recent_col = st.columns([1.5, 1])

    with camera_col:
        st.subheader("Live attendance")
        st.caption("Take a photo to begin a check-in")
        photo = st.camera_input("Camera")

        if photo:
            st.success("Photo captured. Face matching will be connected in the next step.")

    with recent_col:
        st.subheader("Recent check-ins")
        sample = pd.DataFrame([
            {"Name": "Pooja", "Time": "09:02", "Status": "Present"},
            {"Name": "Padma", "Time": "09:08", "Status": "Present"},
            {"Name": "Madhu", "Time": "09:14", "Status": "Present"},
            {"Name": "varsha", "Time": "09:21", "Status": "Present"},
        ])
        st.dataframe(sample, use_container_width=True, hide_index=True)
elif page == "Attendance":
    st.subheader("Attendance records")
    st.info("Your saved attendance records will appear here.")

elif page == "People":
    st.subheader("Registered people")
    st.info("Add a people-management form here.")

elif page == "Reports":
    st.subheader("Reports")
    st.info("Add date filters and attendance summaries here.")

elif page == "Settings":
    st.subheader("Settings")
    st.info("Camera and system settings will go here.")
