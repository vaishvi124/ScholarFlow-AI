from llm import ask_ai


def verification_agent(paper):

    prompt = f"""
    You are an academic research verification agent.

    Paper Title:
    {paper["title"]}

    Original Abstract:
    {paper["abstract"]}

    Generated Analysis:
    {paper["analysis"]}

    Your responsibilities:

    1. Check whether the analysis is supported
       by the original abstract.
    2. Identify unsupported claims.
    3. Identify incorrect technical information.
    4. Remove invented statistics or results.
    5. Provide a corrected analysis.

    Do not introduce new information.
    Clearly distinguish supported claims from
    information that cannot be verified.

    Return:
    - Supported claims
    - Unsupported claims
    - Corrected analysis
    """

    return ask_ai(prompt)