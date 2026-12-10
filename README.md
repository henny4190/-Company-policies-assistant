Company Policies Assistant

1. Project Overview

The Company Policies Assistant is a Python-based application that helps employees find answers to questions about company policies.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from company policy documents and uses the Gemini API to generate clear, natural-language answers based on the retrieved information.

2. Problem Statement

Employees may find it difficult and time-consuming to search through lengthy company policy documents to find specific information.

This project provides a simple question-and-answer system that makes company policy information easier to access.

3. Project Objectives

- Load and process company policy documents.
- Retrieve relevant policy sections based on user questions.
- Generate clear answers using an AI language model.
- Reduce the time spent manually searching policy documents.
- Provide answers grounded in the available policy information.

4. Technologies Used

- Python: Main programming language.
- Google Gemini API: Generates natural-language answers.
- Requests: Sends HTTP requests to the Gemini API.
- Regular Expressions: Helps process and search text.
- Markdown: Stores company policy documents.

5. Project Structure

project/
│
├── app/
│   ├── main.py
│   ├── ingestion.py
│   ├── search.py
│   └── answer.py
│
├── policies/
│   ├── 01_annual_leave_policy.md
│   ├── 02_sick_leave_policy.md
│   ├── 03_remote_and_hybrid_work_policy.md
│   ├── 04_business_travel_policy.md
│   ├── 05_expense_reimbursement_policy.md
│   ├── 06_it_equipment_and_security_policy.md
│   ├── 07_learning_and_development_policy.md
│   ├── 08_parental_leave_policy.md
│   ├── 09_code_of_conduct_gifts_policy.md
│   └── 10_working_hours_and_overtime_policy.md
│
├── gemini_key.txt
└── README.md

6. How the Application Works

The application follows a Retrieval-Augmented Generation (RAG) workflow.

1. Document Ingestion: The application reads Markdown policy files and splits them into individual sections.
2. Information Retrieval: When a user asks a question, the search module identifies relevant policy sections.
3. Answer Generation: The retrieved information is passed to the Gemini API, which generates an answer based on the available policy content.
4. Response: The application displays the generated answer to the user.

9. Example Questions

- How many days of annual leave do employees receive?
- What is the sick leave entitlement?
- What are the requirements for working remotely?
- What happens when an employee loses a company device?
- How many days of maternity leave are provided?
- Can unused annual leave be carried over?

10. Current Project Status

The application successfully loads 48 policy sections from 10 Markdown policy documents.

It supports policy document ingestion, keyword-based retrieval, and AI-generated responses using the Gemini API.

11. Conclusion

The Company Policies Assistant demonstrates how Python, information retrieval, and Large Language Models can be combined to build a practical AI-powered question-and-answer application.

The project aims to make company policy information easier to find, understand, and access.