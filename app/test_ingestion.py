
from ingestion import load_policy_documents

documents = load_policy_documents("policies")

print("Total sections loaded:", len(documents))

for document in documents[:5]:
    print("\nDocument ID:", document["doc_id"])
    print("Section:", document["section"])
    print("Title:", document["title"])
    print("Content:", document["text"][:150])
