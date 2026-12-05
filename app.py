import streamlit as st
from huggingface_hub import InferenceClient
from deep_translator import MyMemoryTranslator

st.title("My Video AI")
pw = st.sidebar.text_input("Password", type="password")
if pw != "12345":
    st.stop()

client = InferenceClient(token=st.secrets["HF_TOKEN"])
prompt = st.text_area("বাংলায় বা ইংরেজিতে লিখুন:")

if st.button("Create Video") and prompt:
    with st.spinner("ভিডিও তৈরি হচ্ছে..."):
        try:
            en_prompt = MyMemoryTranslator(source="bn-IN", target="en-GB").translate(prompt)
        except:
            en_prompt = prompt
        vid = client.text_to_video(en_prompt, model="ali-vilab/text-to-video-ms-1.7b")
        st.video(vid)
