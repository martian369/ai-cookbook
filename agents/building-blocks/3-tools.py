"""
Tools: Enables agents to execute specific actions in external systems.
This component provides the capability to make API calls, database updates, file operations, and other practical actions.


More info: https://platform.openai.com/docs/guides/function-calling?api-mode=responses
"""

import json
import requests
from openai import OpenAI
import os


def get_weather(latitude, longitude):
    response = requests.get(
        f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m"
    )
    data = response.json()
    return data["current"]["temperature_2m"]


def call_function(name, args):
    if name == "get_weather":
        return get_weather(**args)
    raise ValueError(f"Unknown function: {name}")


def intelligence_with_tools(prompt: str) -> str:
    client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  # 如果您没有配置环境变量，请用阿里云百炼API Key将本行替换为：api_key="sk-xxx"
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",  # 填写DashScope SDK的base_url
    )

    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Get current temperature for provided coordinates in celsius.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "latitude": {"type": "number"},
                        "longitude": {"type": "number"},
                    },
                    "required": ["latitude", "longitude"],
                    "additionalProperties": False,
                }
            }
        }
    ]

    input_messages = [{"role": "user", "content": prompt}]

    # Step 1: Call model with tools
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=input_messages,
        tools=tools,
    )

    # Step 2: Handle function calls
    if response.choices[0].message.tool_calls:
        for tool_call in response.choices[0].message.tool_calls:
            if tool_call.type == "function":
                # Step 3: Execute function
                name = tool_call.function.name
                args = json.loads(tool_call.function.arguments)
                result = call_function(name, args)

                # Step 4: Append function call and result to messages
                input_messages.append({
                    "role": "assistant",
                    "tool_calls": [tool_call]
                })
                input_messages.append(
                    {
                        "role": "function",
                        "name": name,
                        "content": str(result),
                        "tool_call_id": tool_call.id
                    }
                )

        # Step 5: Get final response with function results
        final_response = client.chat.completions.create(
            model="qwen-plus",
            messages=input_messages,
        )

        return final_response.choices[0].message.content
    else:
        # No function calls needed
        return response.choices[0].message.content


if __name__ == "__main__":
    result = intelligence_with_tools(prompt="What's the weather like in Paris today?")
    print("Tool Calling Output:")
    print(result)
