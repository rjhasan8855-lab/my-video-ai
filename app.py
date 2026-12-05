import streamlit as st
import fal_client

st.title("My Video AI")
pw = st.sidebar.text_input("Password", type="password")
if pw != "12345":
    st.stop()

prompt = st.text_area("Write video prompt in English:")
if st.button("Create Video") and prompt:
    with st.spinner("Creating video..."):
        res = fal_client.subscribe("fal-ai/wan-t2v", arguments={"prompt": prompt})
        st.video(res["video"]["url"])
