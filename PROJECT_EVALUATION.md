Company Policies Assistant
 
Project Evaluation: Failures, Improvements and Known Limitations

1. Overview

The Company Policies Assistant is a Python-based Retrieval-Augmented Generation (RAG) application designed to help employees retrieve information from company policy documents.

The application processes Markdown policy documents, retrieves relevant sections based on user questions, and uses the Google Gemini API to generate natural-language responses grounded in the retrieved information.

The project contains 10 policy documents, which are processed into 48 sections.

2. Where the Assistant Failed

During development and testing, I identified some limitations in the application's retrieval and response-generation process.

a. Irrelevant Information Retrieval

During an early test involving a question about a lost company device, the search module initially retrieved unrelated policy sections instead of the section containing the relevant loss or theft procedure.

I improved the retrieval logic by introducing topic identification, keyword matching, and section prioritisation to improve the relevance of search results.

b. Handling Questions Outside the Available Policies

When I tested a question about a swimming allowance, the assistant could not find supporting information in the available policy documents.

Although the response correctly avoided inventing an entitlement, the search process retrieved some unrelated sections. This demonstrated the need for better relevance filtering and clearer handling of questions outside the knowledge base.

c. External API Availability

During testing, the Gemini API occasionally returned temporary server errors and quota-related errors.

This affected response generation and demonstrated the importance of handling API failures gracefully.

I improved the answer-generation module by introducing error handling, retry logic for temporary failures, and a fallback response that uses the retrieved policy information when the API is unavailable.

3. What I Would Improve

If I had more time to develop the application, I would focus on the following improvements:

a. Improve Information Retrieval

I would introduce semantic search using embeddings and a vector database. This would help the application understand the meaning and context of questions rather than relying mainly on keyword matching.

b. Improve Response Accuracy

I would strengthen the answer-generation process by ensuring that responses remain strictly grounded in retrieved policy sections. I would also improve source references so users can identify which policy document supports an answer.

c. Expand Testing and Evaluation

I would develop a larger evaluation dataset containing different question types, expected answers, and relevant policy sections. This would help measure retrieval accuracy, answer correctness, and the system's ability to handle unsupported questions.

d. Improve Error Handling

I would further improve API failure handling, response time, and fallback behaviour to make the application more reliable when external services are unavailable.

4. Known Limitations

The current version has some limitations:

- Keyword-based retrieval: The search module primarily uses keyword matching and rule-based prioritisation, so it may not always recognise questions expressed in unfamiliar ways.

- Limited knowledge base: The assistant can only answer questions based on the policy documents provided to it.

- External API dependency: Natural-language answer generation depends on access to the Google Gemini API and a valid API key.

- No automatic policy updates: New or modified policy documents must be added to the knowledge base before their information becomes available.

- No autonomous actions: The application retrieves information and generates answers but does not independently execute tasks or make company decisions.

5. Conclusion

Developing the Company Policies Assistant helped me understand how document ingestion, information retrieval, and Large Language Models can be combined to build a practical RAG application.

The development and testing process also showed me that retrieving relevant information is just as important as generating a natural-language response.

Although the current version has limitations, it provides a functional foundation that can be improved through semantic retrieval, more extensive evaluation, and stronger reliability mechanisms.

This project has strengthened my practical understanding of Python development, API integration, information retrieval, and the application of Large Language Models to real-world problems.
