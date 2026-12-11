import streamlit as st
from checker import check_password

st.set_page_config(page_title="Password Strength Checker", page_icon="🔐")
st.title("🔐 Password Strength Checker")
st.caption("Nothing is stored or sent anywhere. All checks run locally.")

pw = st.text_input("Enter a password", type="password")
if pw:
    r = check_password(pw)
    st.progress(r["score"] / 100)
    st.subheader(f"{r['label']} ({r['score']}/100)")
    c1, c2 = st.columns(2)
    c1.metric("Entropy", f"{r['entropy_bits']} bits")
    c2.metric("Offline crack time", r["crack_time"])
    st.markdown("**Suggestions**")
    for tip in r["feedback"]:
        st.write("•", tip)
