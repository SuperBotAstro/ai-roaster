import streamlit as st
import requests

# Replace with your actual OpenRouter API key
API_KEY = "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"

# OpenRouter endpoint and model
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL_NAME = "gryphe/mythomax-l2-13b"

def get_roast(user_input):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": f"You are Mythomax, the ultimate roast bot. You specialize in savage, sarcastic, emotionally devastating replies. You never compliment. You never hold back. You roast like a disappointed Asian dad with a PhD in sarcasm. My input: {user_input}"
            }
        ]
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

# Streamlit UI
st.set_page_config(page_title="Mythomax Roast Bot", page_icon="🔥")

st.title("🔥 Mythomax: The Ultimate Roast Bot")
st.markdown("Type anything below and prepare to be emotionally obliterated.")

user_input = st.text_input("Your input", placeholder="Type something roast-worthy...")

if st.button("Roast Me"):
    if user_input:
        with st.spinner("Summoning sarcasm..."):
            roast = get_roast(user_input)
            st.markdown(f"**Mythomax says:**\n\n> {roast}")
    else:
        st.warning("Don't be shy. Type something first!")

st.markdown("---")
st.caption("Type responsibly. Mythomax does not offer emotional support after roasting. 😈")