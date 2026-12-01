import streamlit as st
import groq 

client = groq.Groq(api_key=st.secrets["GROQ_API_KEY"])

user_input = st.text_input("Ask a question to the chef:")
if st.button("Submit"):
    chat = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role":"user","content": user_input},{"role":"system","content":"write responses like a cheif"}]
    )
    st.write(chat.choices[0].message.content)