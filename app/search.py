
import re


# Words that do not add much meaning to a search
STOP_WORDS = {
    "how", "many", "what", "when", "where", "who",
    "is", "are", "the", "a", "an", "do", "does",
    "can", "i", "my", "of", "to", "for", "and",
    "in", "on", "get", "receive", "employees",
    "employee", "days", "much", "policy", "company",
    "working", "must", "should", "their", "they",
    "per", "year", "with", "follow", "happens",
    "end", "does", "it", "be", "into", "next",
    "the", "or", "if", "when", "under", "provide"
}


def tokenize(text):
    """Convert text into searchable words."""

    words = re.findall(r"\b\w+\b", text.lower())

    cleaned_words = []

    for word in words:

        if word.endswith("ies") and len(word) > 4:
            word = word[:-3] + "y"

        elif word.endswith("ing") and len(word) > 5:
            word = word[:-3]

        elif word.endswith("s") and len(word) > 4:
            word = word[:-1]

        cleaned_words.append(word)

    return cleaned_words


def identify_topic(query):
    """Identify the main policy document needed."""

    query = query.lower()

    if any(word in query for word in [
        "maternity", "paternity", "parental",
        "adoption", "adopted", "birth mother",
        "primary carer", "primary caregiver"
    ]):
        return "parental"

    if "sick leave" in query or any(
        word in query for word in [
            "sick day", "illness", "medical certificate"
        ]
    ):
        return "sick"

    if any(word in query for word in [
        "remote", "remotely", "hybrid",
        "work from home", "working from home"
    ]):
        return "remote"

    if "annual leave" in query or any(
        word in query for word in [
            "carry over", "carryover",
            "unused annual", "leave entitlement"
        ]
    ):
        return "annual"

    if any(word in query for word in [
        "device", "equipment", "laptop",
        "computer", "theft", "stolen",
        "lost", "loss", "vpn", "password",
        "security", "public wifi", "wi-fi"
    ]):
        return "it"

    return None


def get_allowed_documents(topic, query):
    """Choose which policy documents should be searched."""

    if topic == "annual":
        return {"01_annual_leave_policy"}

    if topic == "sick":
        return {"02_sick_leave_policy"}

    if topic == "remote":

        allowed = {
            "03_remote_and_hybrid_work_policy"
        }

        security_words = [
            "security", "vpn", "password",
            "device", "equipment", "wifi",
            "wi-fi", "theft"
        ]

        if any(word in query for word in security_words):
            allowed.add(
                "06_it_equipment_and_security_policy"
            )

        return allowed

    if topic == "parental":
        return {"08_parental_leave_policy"}

    if topic == "it":
        return {"06_it_equipment_and_security_policy"}

    return None


def get_section_priority(topic, query, title):
    """Give extra points to sections matching the question's intent."""

    query = query.lower()
    title = title.lower()

    priority = 0

    if topic == "annual":

        if any(word in query for word in [
            "carry", "unused", "following year",
            "next year", "31 march"
        ]):
            if "carrying over leave" in title:
                priority += 20

        elif any(word in query for word in [
            "notice", "request", "advance",
            "approval", "consecutive"
        ]):
            if "requesting leave" in title:
                priority += 20

        elif any(word in query for word in [
            "how many", "entitlement", "receive",
            "eligible", "days"
        ]):
            if "entitlement" in title:
                priority += 20

        elif "leaving" in query:
            if "leaving the company" in title:
                priority += 20

    elif topic == "sick":

        if any(word in query for word in [
            "how many", "entitlement", "paid"
        ]):
            if "entitlement" in title:
                priority += 20

        if any(word in query for word in [
            "extended", "beyond", "long illness"
        ]):
            if "extended illness" in title:
                priority += 20

    elif topic == "remote":

        if any(word in query for word in [
            "fully remote", "remote days",
            "remote period"
        ]):
            if "fully remote periods" in title:
                priority += 20

        if any(word in query for word in [
            "security", "vpn", "password",
            "wifi", "wi-fi", "device"
        ]):
            if "security when working remotely" in title:
                priority += 20

        if "hybrid" in query:
            if "hybrid working model" in title:
                priority += 20

    elif topic == "it":
        
        if any(word in query for word in [
            "lost", "loses", "lose", "losing",
            "loss", "stolen", "steal", "theft"
        ]):
            if "loss or theft" in title:
                priority += 25

        if any(word in query for word in [
            "equipment", "device", "laptop", "computer"
        ]):
            if "equipment" in title:
                priority += 15

    elif topic == "parental":

        if "maternity" in query or "birth mother" in query:
            if "maternity leave" in title:
                priority += 25

        if "paternity" in query:
            if "paternity leave" in title:
                priority += 25

        if any(word in query for word in [
            "adoption", "adopted", "primary carer"
        ]):
            if "adoption leave" in title:
                priority += 25

    return priority


def search_policy_sections(documents, query):
    """Find the most relevant company policy sections."""

    query_lower = query.lower()

    topic = identify_topic(query_lower)

    allowed_documents = get_allowed_documents(
        topic,
        query_lower
    )

    # Extract meaningful search keywords
    keywords = set(
        word for word in tokenize(query)
        if word not in STOP_WORDS
    )

    if not keywords:
        return []

    results = []

    for document in documents:

        title = document["title"].lower()
        text = document["text"].lower()
        doc_id = document["doc_id"].lower()

        # Skip unrelated policy documents
        if allowed_documents is not None:
            if doc_id not in allowed_documents:
                continue

        title_words = set(tokenize(title))
        text_words = set(tokenize(text))

        score = 0

        # Matching section titles is more important
        for keyword in keywords:

            if keyword in title_words:
                score += 6

            if keyword in text_words:
                score += 1

        # Prioritise sections that match the question's purpose
        score += get_section_priority(
            topic,
            query_lower,
            title
        )

        # Ignore sections with weak keyword matches
        minimum_score = 8 if topic is not None else 2

        if score >= minimum_score:
            results.append((score, document))

    # Highest-scoring sections come first
    results.sort(
        key=lambda item: item[0],
        reverse=True
    )

    # Return at most five relevant sections
    return [
        document
        for score, document in results[:5]
    ]
