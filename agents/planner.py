from llm import ask_ai


def planning_agent(topic):
    prompt = f"""
    You are an academic research planning agent.

    Break the following topic into 5 focused
    research questions.

    Topic: {topic}

    Return only the research questions.
    """

    return ask_ai(prompt)