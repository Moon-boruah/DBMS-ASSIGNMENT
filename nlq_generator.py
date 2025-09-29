# nlq_generator.py

import os
import textwrap
import google.generativeai as genai

# --- 1. API Configuration ---
# The API key must be set as an environment variable named GEMINI_API_KEY
# You will set this environment variable when testing/running the code.

try:
    api_key = os.environ.get('GEMINI_API_KEY')
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
except Exception as e:
    print(f"ERROR: Could not configure Gemini API. Ensure the GEMINI_API_KEY is set. Details: {e}")
    model = None

def generate_sql_with_gemini(natural_language_query, create_table_statements):
    """
    Generates an SQL query using the Gemini model given a natural language question and schema.
    """
    if model is None:
        return "Model not loaded. Cannot generate SQL."

    # Structured prompt for the AI to understand its task and the schema
    prompt = textwrap.dedent(f"""
    Given the following SQL tables, your job is to write a single, clean SQL query given a user's request.
    DO NOT include any explanation or extra text, only the SQL query.

    ### CREATE TABLE statements (Schema):
    {create_table_statements}

    ### User's question:
    {natural_language_query}

    ### SQL Query:
    """).strip()

    try:
        # Call the model
        response = model.generate_content(prompt)
        # Clean up the response to get only the SQL query
        sql_query = response.text.strip().replace("```sql", "").replace("```", "").strip()
        return sql_query
    except Exception as e:
        return f"API Error: {e}"

if __name__ == '__main__':
    # This block is for testing only. The main test suite runs in test_queries.py
    print("This file contains the core function. Run 'test_queries.py' to see results.")