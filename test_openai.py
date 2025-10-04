import openai

client = openai.OpenAI(api_key="your_api_key_here"
)  # <-- Use your user API key here

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful, friendly chatbot."},
        {"role": "user", "content": "Hello!"}
    ]
)
print(response.choices[0].message.content)