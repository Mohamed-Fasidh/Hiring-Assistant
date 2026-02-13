def build_tech_prompt(tech_stack):

    return f"""
You are a senior technical interviewer.

For EACH technology listed below, generate 3 to 5 real-world,
scenario-based interview questions.

Tech Stack:
{tech_stack}

Instructions:
- Clearly separate questions under each technology.
- Use headings like:

### Python
1.
2.
3.

### Django
1.
2.
3.

- Questions must assess debugging ability, architecture knowledge,
  performance optimization, and real-world implementation.
- Avoid purely theoretical definitions.
"""


def build_summary_prompt(candidate_data, evaluation):

    return f"""
You are a senior recruitment evaluator.

Candidate Profile:
{candidate_data}

Evaluation Metrics:
Overall Score: {evaluation['score']} / 100
Experience Score: {evaluation['experience_score']}
Tech Score: {evaluation['tech_score']}
Recommendation: {evaluation['recommendation']}

Generate:

1. Overall Technical Assessment
2. Strength Areas
3. Potential Gaps
4. Hiring Recommendation
5. Risk Level (Low / Medium / High)

Keep tone professional and concise.
"""
