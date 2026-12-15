from llm import ask_ai


def analysis_agent(paper):

    prompt = f"""
    You are an academic research analysis agent.

    Analyze the following research paper using
    the provided abstract.

    Title: {paper["title"]}
    Abstract: {paper["abstract"]}

    Extract the following information:

    1. Research objective
    2. Problem statement
    3. Proposed methodology
    4. Models and algorithms used
    5. Datasets used
    6. Experimental results and accuracy
    7. Key contributions
    8. Limitations
    9. Future research directions

    Explain everything in simple language.

    Do not invent information.
    If something is not mentioned in the abstract,
    write "Not specified in the abstract."
    """

    return ask_ai(prompt)