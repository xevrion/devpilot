from groq import Groq
from config import Config
from tools import read_file, run_command, search_codebase, write_file
import json

client = Groq(api_key=Config.GROQ_API_KEY)

TOOLS = {
    "read_file": read_file,
    "run_command": run_command,
    "search_codebase": search_codebase,
    "write_file": write_file,
}

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read the contents of a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to the file"}
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_command",
            "description": "Run a shell command and return output",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {"type": "string", "description": "Shell command to run"}
                },
                "required": ["command"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_codebase",
            "description": "Search for a pattern across all Python files",
            "parameters": {
                "type": "object",
                "properties": {
                    "pattern": {
                        "type": "string",
                        "description": "Regex pattern to search for",
                    }
                },
                "required": ["pattern"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to the file"},
                    "content": {"type": "string", "description": "Content to write"},
                },
                "required": ["path", "content"],
            },
        },
    },
]


def run_agent(user_goal):
    print(f"\n🤖 Goal: {user_goal}\n")

    messages = [
        {"role": "system", "content": """You are a helpful dev assistant with access to tools.
        Rules:
        - Always use relative paths like ./tools.py not absolute paths
        - Use simple search patterns like 'def ' not complex regex
        - ALWAYS read relevant files before writing anything
        - When writing a file, write the COMPLETE content in ONE single write_file call
        - Never write a file in chunks or multiple times
        - Be concise in your final answer
        - If a tool returns an error, try a different approach
        """},
        {"role": "user", "content": user_goal},
    ]

    max_iterations = 10  # ← add this
    iteration = 0        # ← and this


    while True:
        # 1. call groq
        if iteration >= max_iterations:    # ← and this check
            print("⚠️  Max iterations reached")
            break
        iteration += 1
        
        try:    
            response = client.chat.completions.create(
                model=Config.MODEL_NAME,
                messages=messages,
                tools=TOOLS_SCHEMA,  # type: ignore
                max_tokens=4096
            )
        except Exception as e:
            print(f"❌ API Error: {e}")
            break

        message = response.choices[0].message

        # 2. check if LLM wants to call a tool
        if message.tool_calls:
            for tool_call in message.tool_calls:
                tool_name = tool_call.function.name
                tool_args = json.loads(tool_call.function.arguments)

                print(f"⚙️  Using tool: {tool_name} with {tool_args}")

                # 3. run the tool
                if tool_name in TOOLS:
                    tool_result = TOOLS[tool_name](**tool_args)
                    print(f"✅ Result: {tool_result}...")  # print first 100 chars
                else:
                    tool_result = f"Error: Unknown tool {tool_name}"

                # 4. append assistant decision + tool result to messages
                messages.append(message)
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(tool_result),
                    }
                )

        else:
            # 5. no tool call — this is the final answer
            print(f"\n💬 Answer: {message.content}")
            break
