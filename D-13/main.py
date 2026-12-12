
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

client = OpenAI(api_key=api_key)

print("AI Chatbot Started!")
print("Type 'exit' to stop.\n")

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("Bot: Goodbye!")
        break

    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            instructions="You are a helpful and friendly assistant. Keep answers simple.",
            input=user_message
        )

        print("Bot:", response.output_text)

    except Exception as error:
        print("Error:", error)
