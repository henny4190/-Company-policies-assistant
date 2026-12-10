
from app.ingestion import load_policy_documents
from app.search import search_policy_sections
from app.answer import generate_answer

# Load policy documents
documents = load_policy_documents("policies")

print(f"Company Policies Assistant")
print(f"Total sections loaded: {len(documents)}")

while True:

    query = input("\nAsk a policy question (or type 'exit'): ")
    
    if not query.strip():
        print("Please enter a question.")
        continue

    if query.lower() == "exit":
        print("Thank you for using the Company Policies Assistant!")
        break

    # Search policies
    results = search_policy_sections(documents, query)

    # Generate an answer
    answer = generate_answer(results, query)

    print("\n" + answer)
