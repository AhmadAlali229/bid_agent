import json
from openai import OpenAI
from dotenv import load_dotenv
from tools import QUERY_DB_TOOL
from db import query_database

load_dotenv()

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

TOOLS = [QUERY_DB_TOOL]
TOOL_MAP = {"query_database": query_database}

def chat(user_message: str):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a bid department assistant. "
                "You have access to a database of bid opportunities. "
                "Use query_database to answer questions. "
                "Always query before answering. Keep responses concise."
            )
        },
        {"role": "user", "content": user_message}
    ]

    while True:
        response = client.chat.completions.create(
            model="llama3.1",
            tools=TOOLS,
            tool_choice="auto",
            temperature=0.1,
            max_tokens=1024,
            messages=messages
        )

        msg = response.choices[0].message
        messages.append(msg)

        if not msg.tool_calls:
            return msg.content

        for tool_call in msg.tool_calls:
            fn_args = json.loads(tool_call.function.arguments)
            result = TOOL_MAP[tool_call.function.name](**fn_args)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, default=str)
            })

if __name__ == "__main__":
    print("Bid Chatbot — type 'exit' to quit\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            break
        if not user_input:
            continue
        response = chat(user_input)
        print(f"\nAgent: {response}\n")