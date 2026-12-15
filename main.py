from agents.comparator import comparison_agent
from agents.researcher import research_agent
from agents.analyzer import analysis_agent
from agents.mentor import mentor_agent
from tools.pdf_downloader import download_pdf


topic = input("Enter your research topic: ")

papers = research_agent(topic)

print(f"\nTotal papers found: {len(papers)}\n")

for i, paper in enumerate(papers, start=1):

    print(f"{i}. {paper['title']}")
    print(f"   Source: {paper['source']}")

    if paper.get("pdf_url") and paper["source"] in [
        "arXiv", "Semantic Scholar"
]:
        print(f"   PDF: {paper['pdf_url']}")

    doi = paper.get("doi")

    if doi:
        print(f"   DOI: https://doi.org/{doi}")
    else:
        print("   DOI: Not available")
        print(f"   Link: {paper['url']}")

    print()

if not papers:
    print("No papers found.")
    exit()

while True:

    choice = input(
        "\nSelect a paper number or type 'exit': "
    ).strip()

    if choice.lower() == "exit":
        break

    if not choice.isdigit():
        print("Enter a valid paper number.")
        continue

    index = int(choice) - 1

    if index < 0 or index >= len(papers):
        print("Invalid paper number.")
        continue

    paper = papers[index]

    print("\nSelected Paper:", paper["title"])

    print("\n1. Quick analysis")
    print("2. Teach me this paper in depth")
    print("3. Return to paper selection")

    action = input("\nChoose an option: ")

    if action == "1":

        print("\nAnalyzing paper...\n")
        print(analysis_agent(paper))

    elif action == "2":

        file_path = download_pdf(paper)

        if file_path:
            mentor_agent(file_path)
        else:
            print("Please provide an accessible PDF.")

    elif action == "3":

        second_choice = input(
            "Enter the second paper number: "
        ).strip()

        if not second_choice.isdigit():
            print("Invalid paper number.")
            continue

        second_index = int(second_choice) - 1

        if second_index < 0 or second_index >= len(papers):
            print("Invalid paper number.")
            continue

        if second_index == index:
            print("Please select a different paper.")
            continue

        second_paper = papers[second_index]

        print("\nComparing papers...")
        print("Paper 1:", paper["title"])
        print("Paper 2:", second_paper["title"])

        result = comparison_agent(paper, second_paper)

        print(result)

    elif action == "4":
        continue

    else:
        print("Invalid option.")