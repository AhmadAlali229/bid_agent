import json
from groq import Groq
from dotenv import load_dotenv
from tools import SAVE_TO_DB_TOOL, QUERY_DB_TOOL
from db import save_to_db, query_database

load_dotenv()
client = Groq()

TOOLS = [SAVE_TO_DB_TOOL, QUERY_DB_TOOL]

TOOL_MAP = {
    "save_to_db": save_to_db,
    "query_database": query_database,
}

def run_agent(user_message: str):
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # best Groq model for tool calling
            tools=TOOLS,
            messages=messages
        )

        msg = response.choices[0].message
        messages.append(msg)

        if not msg.tool_calls:
            print("\nAgent:", msg.content)
            break

        # Handle tool calls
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
