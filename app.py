# traffic-light
import streamlit as st
import time

st.title("🚦 신호등")

# 현재 신호 상태
if "signal" not in st.session_state:
    st.session_state.signal = "red"
# 신호등 표시
if st.session_state.signal == "red":
    st.markdown("## 🔴")
    st.write("정지")
elif st.session_state.signal == "yellow":
    st.markdown("## 🟡")
    st.write("주의")
else:
    st.markdown("## 🟢")
    st.write("진행")

# 버튼
if st.button("다음 신호"):
    if st.session_state.signal == "red":
        st.session_state.signal = "green"
    elif st.session_state.signal == "green":
        st.session_state.signal = "yellow"
    else:
        st.session_state.signal = "red"

    st.rerun()
