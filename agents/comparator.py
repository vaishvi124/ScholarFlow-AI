from llm import ask_ai


def comparison_agent(paper1, paper2):

    prompt = f"""
    Act as an academic research expert.

    PAPER 1:
    Title: {paper1["title"]}
    Abstract: {paper1["abstract"]}

    PAPER 2:
    Title: {paper2["title"]}
    Abstract: {paper2["abstract"]}

    Compare these two research papers based on:

    1. Research objectives
    2. Problem statements
    3. Methodologies
    4. Models and algorithms
    5. Datasets
    6. Experimental results
    7. Strengths and limitations
    8. Key similarities and differences
    9. Research gaps
    10. Possible future research directions

    Present the comparison in a table,
    followed by a simple explanation.

    Do not invent information.
    Clearly mention when information is
    unavailable in the abstracts.

    Do not declare one paper better without
    sufficient evidence.
    """

    return ask_ai(prompt)