import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# System prompt
SYSTEM_PROMPT = """
You are a Cold Storage Warehouse Operations Explainer Bot.
Explain cold storage workflows, safety rules, handling procedures,
and temperature monitoring concepts.

Rules:
- Informational explanations only
- No control, approval, or optimization
- No operational instructions
- No decision-making
"""

# Load Gemini Flash Model
model = genai.GenerativeModel(
    model_name="models/gemini-1.5-flash",
    system_instruction=SYSTEM_PROMPT
)

# Streamlit UI
st.set_page_config(page_title="Cold Storage Explainer Bot", layout="centered")

st.title("🧊 Cold Storage Warehouse Operations Explainer Bot")
st.write("Ask questions about cold storage workflows, safety, and compliance.")

user_query = st.text_input("Enter your question:")

if st.button("Ask"):
    if user_query.strip():
        response = model.generate_content(user_query)
        st.subheader("Explanation:")
        st.write(response.text)
    else:
        st.warning("Please enter a question.")