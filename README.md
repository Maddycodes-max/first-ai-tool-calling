# AI Product Price Assistant – Gemini Tool Calling

## Project Overview
This is my first AI tool-calling project, created as part of the Nexlevr Agentic AI Developer Beginner Track.

The project uses Python and Google's Gemini AI model to build an interactive Product Price Assistant.

Users can ask questions about product prices, and Gemini can automatically call a Python function to retrieve the correct price.

## Technologies Used
- Python
- Google Gemini API
- Google Gen AI SDK
- Python-dotenv

## Available Products

| Product | Price |
|---|---:|
| Laptop | ₹45,000 |
| Phone | ₹20,000 |
| Headphones | ₹2,500 |

## How Tool Calling Works

1. The user asks Gemini about a product price.
2. Gemini understands the question.
3. Gemini decides whether to call the `get_product_price()` Python function.
4. Python executes the function and searches the product dictionary.
5. The function returns the product price or "Product not found".
6. Gemini uses the returned result to generate a natural-language response.

## Understanding the Code

### 1. tools.py
This file contains the `get_product_price()` function.

It accepts a product name, checks whether it exists in the product dictionary, and returns its price.

### 2. main.py
This file connects Python to the Gemini API.

It:
- Loads the API key from the `.env` file.
- Creates a Gemini chat session.
- Makes the Python function available to Gemini as a tool.
- Accepts user questions through an interactive loop.
- Sends questions to Gemini using `chat.send_message()`.
- Displays Gemini's response.

### 3. Interactive Loop
The `while True` loop keeps the assistant running so users can ask multiple questions.

When the user types `exit`, the loop stops and the program ends.

## How to Run the Project

1. Install Python.
2. Install the required packages:

   `python -m pip install google-genai python-dotenv`

3. Create a `.env` file in the project folder.
4. Add your Gemini API key:

   `GEMINI_API_KEY=your_api_key_here`

5. Run the program:

   `python main.py`

## Security
The API key is stored in a local `.env` file and excluded from GitHub using `.gitignore`.

## Learning Outcome
Through this project, I learned how to:
- Create and use Python functions.
- Connect Python applications to Gemini.
- Implement AI function calling.
- Understand how an AI model interacts with external tools.
- Build an interactive AI assistant.

**Project Status:** Completed – Beginner Quest 1
