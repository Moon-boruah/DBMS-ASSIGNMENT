# DBMS: Natural Language to SQL Generation Project (V1-V10)

**Submitted By:** MRIDUPAWAN BORUAH
**Roll Number:** 230719207072

---

## 1. Project Goal

This project implements a high-accuracy system for converting Natural Language Queries (NLQ) into executable SQL queries, fulfilling the requirements for assignments V1 through V10.

## 2. Methodology: ML-Based Generation

This solution uses a **State-of-the-Art Large Language Model (LLM)** for superior accuracy and robustness in handling complex queries (V6-V10), which the simple V1/V4 rule-based approach cannot reliably manage.

* **Model Used:** Google Gemini 1.5 Flash (via API)
* **Core Logic:** The Python script (`nlq_generator.py`) performs **Prompt Engineering**, sending the user's question and the database schema (`CREATE TABLE` statements) to the Gemini API, which returns the desired SQL query.
* **Advantages:** This approach inherently handles variations in phrasing (V7), multi-condition logic (V2), and complex structures like JOINs (V6) and Subqueries (V8, V10) with high reliability.

## 3. Files in this Repository

| File | Description |
| :--- | :--- |
| `nlq_generator.py` | Contains the core Python function for generating SQL via the Gemini API. |
| `test_queries.py` | The test runner script that defines the schema, runs all V1-V10 test cases, and prints the results. |
| `README.md` | This project report and guide. |

## 4. How to Run the Project

1.  **Install Dependencies:** Install the required Python library: `pip install google-generativeai`
2.  **Set API Key:** Get a free API key from Google AI Studio and set it as an environment variable named `GEMINI_API_KEY` on your system (e.g., using your shell or a `.env` file).
3.  **Execute Tests:** Run the test script from your terminal: `python test_queries.py`