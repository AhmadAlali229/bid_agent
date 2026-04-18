import json
from openai import OpenAI
from dotenv import load_dotenv
from tools import SAVE_TO_DB_TOOL, QUERY_DB_TOOL, CREATE_PRESENTATION_TOOL
from db import save_to_db, query_database
from presentation import create_presentation

load_dotenv()

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

TOOLS = [SAVE_TO_DB_TOOL, QUERY_DB_TOOL, CREATE_PRESENTATION_TOOL]

TOOL_MAP = {
    "save_to_db": save_to_db,
    "query_database": query_database,
    "create_presentation": create_presentation,
}

def run_agent(user_message: str):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a bid processing assistant. "
                "When processing an email, call save_to_db first, then create_presentation. "
                "Call each tool once. Always provide all required fields. "
                "Never skip arguments."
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
            print("\nAgent:", msg.content)
            break

        for tool_call in msg.tool_calls:
            fn_name = tool_call.function.name
            fn_args = json.loads(tool_call.function.arguments)
            print(f"\n[Calling tool: {fn_name} with {fn_args}]")

            result = TOOL_MAP[fn_name](**fn_args)
            print(f"[Tool result: {result}]")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, default=str)
            })