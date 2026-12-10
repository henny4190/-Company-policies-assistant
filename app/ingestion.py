from pathlib import Path
import re


def load_policy_documents(policy_folder):
    """
    Read Markdown policy files and split them into sections.
    """

    policy_path = Path(policy_folder)

    if not policy_path.is_absolute():
        policy_path = Path(__file__).resolve().parent.parent / policy_path

    documents = []

    # Find all Markdown files
    files = sorted(policy_path.glob("*.md"))

    if not files:
        raise FileNotFoundError(
            f"No Markdown policy files found in {policy_folder}"
        )

    for file_path in files:

        # Read the document
        content = file_path.read_text(encoding="utf-8")

        # Use the filename as the document ID
        doc_id = file_path.stem

        # Find numbered section headings
        pattern = r"^##\s+(\d+)\.\s+(.+)$"

        matches = list(
            re.finditer(pattern, content, re.MULTILINE)
        )

        for index, match in enumerate(matches):

            section_number = match.group(1)
            section_title = match.group(2).strip()

            # Start after the current heading
            start = match.end()

            # Stop at the next section heading
            if index + 1 < len(matches):
                end = matches[index + 1].start()
            else:
                end = len(content)

            section_text = content[start:end].strip()

            # Store the section
            documents.append({
                "doc_id": doc_id,
                "section": section_number,
                "title": section_title,
                "text": section_text
            })

    return documents
