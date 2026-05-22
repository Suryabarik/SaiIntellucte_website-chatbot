from groq import Groq

client = Groq(api_key="YOUR_GROQ_API_KEY")

def ask_ai(website_content, question):

    prompt = f"""
    Website Content:
    {website_content}

    User Question:
    {question}
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content