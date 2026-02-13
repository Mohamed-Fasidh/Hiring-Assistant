#  TalentScout Hiring Assistant  
### AI/ML Internship Submission – Open-Source LLM Edition

---

##  Project Overview

TalentScout Hiring Assistant is an AI-powered technical screening chatbot designed to simulate the initial candidate evaluation process for a fictional recruitment agency specializing in technology roles.

The system collects structured candidate information and dynamically generates technical interview questions based on the candidate’s declared tech stack. It ensures contextual flow, structured prompting, and controlled LLM outputs.

This project demonstrates practical application of:

- Prompt Engineering
- LLM Integration (Open-Source)
- State-Based Conversation Management
- Data Validation & Privacy Handling
- Modular System Design

---

##  Key Features

-  Structured step-by-step candidate intake
-  Dynamic tech-stack based question generation
-  Scenario-based technical questions
-  Candidate scoring system (0–100)
-  Recruiter evaluation summary generation
-  Sentiment analysis integration
-  GDPR-aware simulated storage
-  Modular architecture
-  Docker-ready deployment
-  Open-source LLM via Ollama (No paid API)

---

##  System Architecture

```
Streamlit UI
        ↓
State Machine (Flow Control)
        ↓
Prompt Engineering Layer
        ↓
Open-Source LLM (Mistral / LLaMA via Ollama)
        ↓
Scoring Engine
        ↓
Recruiter Summary Generator
        ↓
Simulated Secure Storage
```

---

##  Prompt Engineering Strategy

###  Role-Based Prompting

Two structured roles are used:

- **Senior Technical Interviewer** → Generates per-technology technical questions
- **Recruitment Evaluator** → Produces candidate summary and evaluation

This ensures contextual clarity and structured output formatting.

---

###  Per-Technology Question Structuring

The model is instructed to:

- Generate questions separately under each technology
- Use clear headings (e.g., Python, Django)
- Avoid mixing topics
- Maintain numbering consistency

This ensures professional formatting and readability.

---

###  Scenario-Based Question Design

Prompts explicitly instruct the model to generate:

- Real-world scenario questions
- Debugging-based questions
- Architecture-related questions
- Performance optimization scenarios

This avoids shallow theoretical definitions.

---

###  Controlled Output Size

To optimize performance on CPU-based systems:

- Token limits are applied
- Question count per technology is controlled
- Redundant model calls are avoided

This ensures responsiveness even on 8GB RAM systems.

---

###  Context Control via State Machine

A strict step-based state machine:

- Collects structured candidate data
- Prevents conversation deviation
- Maintains purpose alignment
- Ensures predictable flow

---

##  Data Privacy & GDPR Considerations

This project follows GDPR principles:

- Data minimization (only required fields collected)
- Purpose limitation (used only for screening)
- Local simulated storage
- No third-party API sharing
- No persistent cloud storage of personal data

All candidate data remains local and simulated for demonstration purposes.

---

## ⚙ Model Selection Rationale

This system uses open-source LLMs via **Ollama** instead of proprietary APIs to:

- Avoid API costs
- Ensure local inference
- Protect candidate data
- Demonstrate open-source LLM deployment capability
- Enable offline operation

Supported models:
- `mistral`
- `llama3`
- `phi`

---

##  Installation & Setup

###  Install Ollama

Download from:
https://ollama.com

---

###  Pull Model

Example:

```
ollama pull mistral
```

or

```
ollama pull llama3
```

---

###  Install Dependencies

```
pip install -r requirements.txt
```

---

###  Run Application

```
streamlit run app.py
```

App runs at:

```
http://localhost:8501
```

---

##  Docker Deployment (Optional)

Build:

```
docker build -t talentscout .
```

Run:

```
docker run -p 8501:8501 talentscout
```

---

##  Evaluation Alignment (Assignment Criteria)

###  Technical Proficiency (40%)

- Structured hiring workflow
- LLM integration
- Modular architecture
- Scoring engine
- Controlled generation

###  Problem-Solving & Critical Thinking (30%)

- State-based flow control
- Per-tech structured prompting
- Scenario-based questioning
- Performance optimization

###  User Interface & Experience (15%)

- Clean Streamlit UI
- Chat-style interface
- Progress tracking
- Clear question formatting

###  Documentation & Presentation (10%)

- Detailed README
- Prompt explanation
- Architecture description
- Deployment instructions

###  Optional Enhancements (5%)

- Sentiment analysis
- Recruiter summary generation
- Scoring system
- Model switching capability
- Docker support

---

##  Performance Considerations

The system runs locally on:

- 8GB RAM
- CPU-based inference

Performance is optimized by:

- Limiting token generation
- Structured prompts
- Reducing unnecessary LLM calls
- Generating per-technology questions in a controlled manner

---

##  Challenges & Solutions

### Challenge 1: Long Response Times on CPU
**Solution:** Reduced token count and controlled question count per technology.

### Challenge 2: Mixed-topic Question Generation
**Solution:** Explicit per-technology heading enforcement in prompts.

### Challenge 3: Context Drift
**Solution:** Implemented strict state machine control.

### Challenge 4: Handling Invalid Inputs
**Solution:** Added validation layer and fallback response handler.

---

##  Future Improvements

- Cloud deployment with GPU acceleration
- Multi-language support
- Persistent recruiter dashboard
- Database-backed storage
- Automated resume parsing integration

---

##  Conclusion

TalentScout Hiring Assistant demonstrates practical implementation of:

- Open-source LLM integration
- Advanced prompt engineering
- Structured conversation flow
- Technical evaluation automation
- Scalable and modular design

This project fulfills all assignment requirements and includes additional enhancements for professional-level submission.

---

**Developed for AI/ML Internship Submission**
