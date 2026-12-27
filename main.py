import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import get_product_price

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        tools=[get_product_price],
        system_instruction="You are a product price assistant. All product prices are in Indian Rupees (INR). Always display prices with ₹."
    )
)

print("Welcome to Product Price Assistant!")
print("Type 'exit' to stop.")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    response = chat.send_message(question)

    print("AI:", response.text)