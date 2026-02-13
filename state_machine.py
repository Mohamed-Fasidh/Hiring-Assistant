
FLOW = [
    "full_name",
    "email",
    "phone",
    "experience",
    "position",
    "location",
    "tech_stack",
    "technical_questions",
    "completed"
]

def get_next_step(step, user_input, data):

    if step == "greeting":
        return {"next_step": "full_name", "data": data}

    if step in FLOW:
        data[step] = user_input
        index = FLOW.index(step)
        if index + 1 < len(FLOW):
            return {"next_step": FLOW[index + 1], "data": data}

    return {"next_step": "completed", "data": data}
