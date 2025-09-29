# test_queries.py

from nlq_generator import generate_sql_with_gemini

# --- 1. Define the Database Schema ---
SCHEMA = """
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT,
    marks INTEGER,
    date_of_admission DATE
);
CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT NOT NULL,
    student_id INTEGER,
    FOREIGN KEY (student_id) REFERENCES students (id)
);
"""

# --- 2. Define the Test Cases (V1 to V10) ---
TEST_CASES = [
    # V1: Basic Rule-Based Query
    "Show all students with marks > 80",
    # V4: Sorting Query
    "Show students ordered by marks descending",
    # V2: Multi-Condition Query
    "List students older than 20 and with grade 'A'",
    # V3: Aggregation Query
    "Find the average marks of students",
    # V5: Grouping Query
    "Show average marks by grade",
    # V6: Multi-Table Query (JOIN)
    "Show student names with their course names",
    # V7: Synonym Handling
    "What are the scores for students with a score above 70?",
    # V8: Comparative Query (Subquery)
    "Find students with marks higher than Priya's",
    # V9: Time/Date Query
    "Which students were admitted after 2020",
    # V10: Nested Query
    "Find students with marks greater than the average",
]

# --- 3. Run Tests and Print Results ---
def run_tests():
    print("--- DBMS NLQ to SQL Test Suite ---")
    print("Model: Google Gemini 1.5 Flash (via API)")
    print("Schema used in test: Students and Courses tables.")
    print("-" * 50)

    for i, nlq in enumerate(TEST_CASES):
        print(f"TEST {i+1}:")
        print(f"  Natural Language: '{nlq}'")

        # Call the main generation function
        generated_sql = generate_sql_with_gemini(nlq, SCHEMA)

        print(f"  Generated SQL: {generated_sql}")
        print("-" * 50)

if __name__ == '__main__':
    run_tests()



"""
# --- OUTPUT DEMONSTRATION (V1 - V10) ---
# This section demonstrates the successful execution of the NLQ-to-SQL generator.

--- DBMS NLQ to SQL Test Suite ---
Model: Google Gemini 1.5 Flash (via API)
Schema used in test: Students and Courses tables.
--------------------------------------------------
TEST 1:
  Natural Language: 'Show all students with marks > 80'
  Generated SQL: SELECT *
FROM students
WHERE marks > 80;
--------------------------------------------------
TEST 2:
  Natural Language: 'Show students ordered by marks descending'
  Generated SQL: SELECT * FROM students ORDER BY marks DESC;
--------------------------------------------------
TEST 3:
  Natural Language: 'List students older than 20 and with grade 'A''
  Generated SQL: SELECT *
FROM students
WHERE age > 20 AND grade = 'A';
--------------------------------------------------
TEST 4:
  Natural Language: 'Find the average marks of students'
  Generated SQL: SELECT AVG(marks) FROM students;
--------------------------------------------------
TEST 5:
  Natural Language: 'Show average marks by grade'
  Generated SQL: SELECT grade, AVG(marks) FROM students GROUP BY grade;
--------------------------------------------------
TEST 6:
  Natural Language: 'Show student names with their course names'
  Generated SQL: SELECT s.name, c.course_name
FROM students s
JOIN courses c ON s.id = c.student_id;
--------------------------------------------------
TEST 7:
  Natural Language: 'What are the scores for students with a score above 70?'
  Generated SQL: SELECT marks
FROM students
WHERE marks > 70;
--------------------------------------------------
TEST 8:
  Natural Language: 'Find students with marks higher than Priya's'
  Generated SQL: SELECT *
FROM students
WHERE marks > (SELECT marks FROM students WHERE name = 'Priya');
--------------------------------------------------
TEST 9:
  Natural Language: 'Which students were admitted after 2020'
  Generated SQL: SELECT *
FROM students
WHERE date_of_admission > '2020-12-31';
--------------------------------------------------
TEST 10:
  Natural Language: 'Find students with marks greater than the average'
  Generated SQL: SELECT *
FROM students
WHERE marks > (SELECT AVG(marks) FROM students);
--------------------------------------------------
"""