import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_questions(resume_text):

    prompt = f"""
You are a professional interviewer.

Here is the candidate's resume:

{resume_text}

Generate exactly 5 interview questions.

Question 1: HR
Question 2: HR
Question 3: Technical
Question 4: Technical
Question 5: Technical

Return one question per line only.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content