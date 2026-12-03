import google.generativeai as genai

genai.configure(api_key="AIzaSyAQy56HNMxyPbqCSJ1cudOLfLT8nP0frGY")

model = genai.GenerativeModel("gemini-2.5-flash")


# Part 1
# def check_sql(query):

#     prompt = f"""
#     Check this SQL query.

#     Query:
#     Select * from employees

#     Return:
#     1. Errors
#     2. Correct Query
#     3. Explanation
#     """

#     response = model.generate_content(prompt)

#     return response.text


# Part 2
# def check_sql(query):

#     prompt = f"""
#     You are an expert SQL assistant.

#     Analyze the following SQL query:

#     {query}

#     Tasks:
#     1. Check whether the query is valid.
#     2. Identify syntax errors.
#     3. Identify logical errors.
#     4. Provide the corrected SQL query.
#     5. Explain the corrections.

#     Return the response in this format:

#     Status: Correct / Incorrect

#     Errors:
#     - Error 1
#     - Error 2

#     Corrected Query:
#     <query>

#     Explanation:
#     <explanation>
#     """

#     response = model.generate_content(prompt)

#     return response.text


# Part 3
def check_sql(query):

    prompt = f"""
You are a professional SQL reviewer.

The user's SQL query is:

{query}

IMPORTANT:
- Analyze ONLY the user's query above.
- Do NOT analyze any example query.
- If the query contains mistakes, identify them.
- Generate the corrected query.
- Explain each correction.
- If the query is already correct, explain what it does.

Response Format:

Status:
Correct / Incorrect

Errors:
(List all errors)

Corrected Query:
(Provide corrected SQL)

Explanation:
(Explain the corrections or the query)
"""

    response = model.generate_content(prompt)

    return response.text