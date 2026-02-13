import streamlit as st
from llm_engine import generate_llm_response
from state_machine import get_next_step, FLOW
from storage import save_candidate_data
from utils.validators import validate_email, validate_phone, validate_experience
from utils.sentiment import analyze_sentiment
from utils.fallback import fallback_response
from prompts import build_tech_prompt, build_summary_prompt
from scoring import generate_evaluation

st.set_page_config(page_title="TalentScout Hiring Assistant", page_icon="🤖")

# ------------------------
# Session Initialization
# ------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "step" not in st.session_state:
    st.session_state.step = "greeting"

if "candidate_data" not in st.session_state:
    st.session_state.candidate_data = {}

# ------------------------
# Greeting
# ------------------------
if st.session_state.step == "greeting":
    greeting = (
        "👋 Welcome to TalentScout!\n\n"
        "I will guide you through a structured technical screening process.\n"
        "Let’s begin.\n\n"
        "Please provide your **Full Name**."
    )
    st.session_state.messages.append({"role": "assistant", "content": greeting})
    st.session_state.step = "full_name"

st.title("🤖 TalentScout Hiring Assistant (Mistral Edition)")
st.markdown("AI-powered structured technical screening assistant.")

if st.session_state.step in FLOW:
    st.progress(FLOW.index(st.session_state.step) / len(FLOW))

# ------------------------
# Chat Input
# ------------------------
user_input = st.chat_input("Enter your response...")

if user_input:

    if user_input.lower() in ["exit", "quit", "bye"]:
        save_candidate_data(st.session_state.candidate_data)
        st.success("Thank you for completing the screening. Our recruitment team will review your profile.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": user_input})
    analyze_sentiment(user_input)

    try:

        # ------------------------
        # Validation Layer
        # ------------------------
        if st.session_state.step == "email" and not validate_email(user_input):
            raise ValueError("Please enter a valid email address.")

        if st.session_state.step == "phone" and not validate_phone(user_input):
            raise ValueError("Please enter a valid phone number.")

        if st.session_state.step == "experience" and not validate_experience(user_input):
            raise ValueError("Please enter valid numeric experience in years.")

        next_data = get_next_step(
            st.session_state.step,
            user_input,
            st.session_state.candidate_data
        )

        st.session_state.step = next_data["next_step"]
        st.session_state.candidate_data = next_data["data"]

        # ------------------------
        # Technical Question Phase
        # ------------------------
        if st.session_state.step == "technical_questions":
            tech_stack = st.session_state.candidate_data.get("tech_stack", "")
            prompt = build_tech_prompt(tech_stack)

            with st.spinner("Generating structured technical questions..."):
                response = generate_llm_response(prompt)

        # ------------------------
        # Completion Phase
        # ------------------------
        elif st.session_state.step == "completed":

            evaluation = generate_evaluation(st.session_state.candidate_data)

            summary_prompt = build_summary_prompt(
                st.session_state.candidate_data,
                evaluation
            )

            with st.spinner("Generating recruiter evaluation..."):
                response = generate_llm_response(summary_prompt)

            save_candidate_data(st.session_state.candidate_data)

        else:
            response = f"Please provide your **{st.session_state.step.replace('_',' ').title()}**."

    except Exception as e:
        response = str(e)

    st.session_state.messages.append({"role": "assistant", "content": response})

# ------------------------
# Render Chat
# ------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
