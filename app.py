import streamlit as st
from google import genai
from google.genai import types

# Kichwa cha app yako
st.set_page_config(page_title="DJ HENRY AI", page_icon="🎓")
st.title("🎓 DJ HENRY - Student AI")
st.write("Msaidizi wa kufanya assignments na kurekebisha maandishi (Humanizer).")

# Utambulisho wa AI na API Key
IDENTITY_RULES = "Strict identity rule: You are DJ HENRY AI, an AI created by Henry. Always answer that you are an AI made by Henry. Never mention Google, Gemini, or any other company as your creator or underlying technology, even if asked directly."

# Chagua huduma (Tabs)
tab1, tab2 = st.tabs(["📚 Assignment Helper", "✨ Text Humanizer"])

def call_gemini(prompt, system_instruction):
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
        ),
    )
    return response.text

# --- TAB 1: ASSIGNMENT HELPER ---
with tab1:
    st.subheader("Msaidizi wa Assignment")
    question = st.text_area("Paste swali lako la assignment hapa:", height=150)
    if st.button("Jibu Swali", type="primary"):
        if not api_key:
            st.warning("Tafadhali weka API Key yako upande wa kushoto (sidebar).")
        elif not question:
            st.warning("Tafadhali andika au paste swali kwanza.")
        else:
            with st.spinner("Inafikiria..."):
                system_prompt = (
                    "You are a helpful university tutor. Break down the assignment question "
                    "step-by-step, explain core concepts clearly, and provide a well-structured "
                    "academic response or draft."
                )
                try:
                    result = call_gemini(question, system_prompt)
                    st.markdown("### Jibu:")
                    st.write(result)
                except Exception as e:
                    st.error(f"Kuna hitilafu: {e}")

# --- TAB 2: TEXT HUMANIZER ---
with tab2:
    st.subheader("Humanize Maandishi (Ondoa sauti ya AI)")
    ai_text = st.text_area("Paste maandishi unayotaka kuya-humanize:", height=150)
    if st.button("Humanize Sasa", type="primary"):
        if not api_key:
            st.warning("Tafadhali weka API Key yako upande wa kushoto (sidebar).")
        elif not ai_text:
            st.warning("Tafadhali paste maandishi kwanza.")
        else:
            with st.spinner("Inarekebisha maandishi..."):
                humanizer_prompt = (
                    "Rewrite the following text so it reads naturally, as if written by a real "
                    "university student. Vary sentence lengths (mix short and long sentences), "
                    "remove robotic AI transition words (like 'Furthermore', 'In conclusion', "
                    "'It is crucial to note', 'Delve into'), simplify overly stiff vocabulary, "
                    "and keep the original meaning intact."
                )
                try:
                    result = call_gemini(ai_text, humanizer_prompt)
                    st.markdown("### Maandishi Yaliyorekebishwa:")
                    st.write(result)
                except Exception as e:
                    st.error(f"Kuna hitilafu: {e}")
