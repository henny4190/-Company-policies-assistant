
from pathlib import Path
import requests
import time


# Locate the API key file
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
KEY_FILE = PROJECT_FOLDER / "gemini_key.txt"


# Gemini API settings
MODEL = "gemini-3.5-flash"

URL = (
    f"https://generativelanguage.googleapis.com/v1beta/"
    f"models/{MODEL}:generateContent"
)


def generate_answer(results, query):

    if not results:
        return "I couldn't find relevant information in the company policies."

    # Read API key
    try:
        api_key = KEY_FILE.read_text(encoding="utf-8").strip()

    except FileNotFoundError:
        return "Error: Gemini API key file was not found."

    if not api_key:
        return "Error: Your Gemini API key file is empty."

    # Prepare policy information
    policy_context = ""

    for item in results:
        policy_context += (
            f"\nPolicy: {item['doc_id']}\n"
            f"Section: {item['title']}\n"
            f"Information: {item['text']}\n"
        )

    # Prepare policy references
    sources = "\n".join(
        f"- {item['title']} ({item['doc_id']})"
        for item in results
    )

    # Fallback when Gemini is unavailable
    def policy_fallback(message):

        return (
            message
            + "\n\nRelevant information retrieved "
            "directly from the company policies:\n"
            + policy_context
            + "\nRetrieved policy sections:\n"
            + sources
        )

    # Prepare instructions for Gemini
    prompt = f"""
You are a helpful Company Policies Assistant.

Answer the employee's question using ONLY the
company policy information provided below.

Rules:
1. Do not invent company policies.
2. Do not make up information.
3. If the information is insufficient, say so.
4. Give clear and direct answers.
5. Preserve important numbers, dates and conditions.
6. Provide a complete answer.
7. Do not omit important conditions or exceptions.
8. If multiple policy rules apply, explain all relevant rules.
9. Finish every sentence and do not stop mid-sentence.

Company policy information:
{policy_context}

Employee's question:
{query}
"""

    # API request headers
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }

    # API request data
    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.2,
            "maxOutputTokens": 1500
        }
    }

    # Try Gemini up to 3 times
    for attempt in range(3):

        try:
            response = requests.post(
                URL,
                headers=headers,
                json=data,
                timeout=90
            )

            # Successful API response
            if response.status_code == 200:

                result = response.json()

                candidates = result.get("candidates", [])

                if not candidates:
                    return (
                        "Gemini did not generate an answer. "
                        "Please try asking the question again."
                    )

                candidate = candidates[0]

                finish_reason = candidate.get(
                    "finishReason",
                    "UNKNOWN"
                )

                parts = candidate.get(
                    "content", {}
                ).get("parts", [])

                answer = "\n".join(
                    part["text"]
                    for part in parts
                    if "text" in part
                ).strip()

                if not answer:
                    return "Gemini returned an empty answer."

                # Check for incomplete answers
                if finish_reason == "MAX_TOKENS":

                    return (
                        answer
                        + "\n\nWARNING: This answer may be "
                        "incomplete because Gemini reached "
                        "its output-token limit. "
                        "Please ask a follow-up question."
                        + "\n\nRetrieved policy sections:\n"
                        + sources
                    )

                # Handle unexpected stopping reasons
                if finish_reason != "STOP":

                    return (
                        "Gemini could not complete the answer. "
                        f"Reason: {finish_reason}\n\n"
                        "Please try asking the question again."
                    )

                # Return complete answer and references
                return (
                    answer
                    + "\n\nRetrieved policy sections:\n"
                    + sources
                )

            # Check whether HTTP 429 means quota exhaustion
            if response.status_code == 429:

                try:
                    error_data = response.json().get(
                        "error", {}
                    )

                    error_message = (
                        error_data.get("message", "")
                        + " "
                        + error_data.get("status", "")
                    ).lower()

                except ValueError:
                    error_message = response.text.lower()

                quota_indicators = [
                    "quota",
                    "resource_exhausted",
                    "daily limit",
                    "per day",
                    "free_tier"
                ]

                quota_exhausted = any(
                    indicator in error_message
                    for indicator in quota_indicators
                )

                if quota_exhausted:

                    return policy_fallback(
                        "Gemini's API quota has been reached. "
                        "Please try again after the quota resets."
                    )

            # Retry temporary rate-limit and server errors
            if response.status_code == 429 or response.status_code >= 500:

                if attempt < 2:

                    print(
                        "Gemini is temporarily unavailable. "
                        f"Retrying ({attempt + 1}/3)..."
                    )

                    time.sleep(2 ** (attempt + 1))
                    continue

                return policy_fallback(
                    "Gemini is temporarily unavailable "
                    "after 3 attempts."
                )

            # Handle other API errors
            return (
                f"Gemini API error ({response.status_code}): "
                f"{response.text[:1000]}"
            )

        except requests.exceptions.Timeout:

            if attempt < 2:

                print(
                    "Request timed out. "
                    f"Retrying ({attempt + 1}/3)..."
                )

                time.sleep(2 ** (attempt + 1))
                continue

            return policy_fallback(
                "Gemini request timed out after 3 attempts."
            )

        except requests.exceptions.ConnectionError:

            if attempt < 2:

                print(
                    "Connection problem. "
                    f"Retrying ({attempt + 1}/3)..."
                )

                time.sleep(2 ** (attempt + 1))
                continue

            return policy_fallback(
                "Could not connect to Gemini after 3 attempts."
            )

        except requests.exceptions.RequestException as error:

            return policy_fallback(
                f"Gemini connection error: {error}"
            )

        except (KeyError, IndexError, ValueError):

            return policy_fallback(
                "Gemini returned an unexpected response."
            )

    return policy_fallback(
        "Gemini is currently unavailable."
    )
