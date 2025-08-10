"""
Recovery: Manages failures and exceptions gracefully in agent workflows.
This component implements retry logic, fallback processes, and error handling to ensure system resilience.
"""

from typing import Optional
from openai import OpenAI
import os
import json
from pydantic import BaseModel


class UserInfo(BaseModel):
    name: str
    email: str
    age: Optional[int] = None  # Optional field


def resilient_intelligence(prompt: str) -> str:
    client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", 
    )

    # Get structured output
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=[
            {
                "role": "system", 
                "content": "Extract user information from the text as a JSON object with the following schema: {\"name\": string, \"email\": string, \"age\": number|null}"
            },
            {"role": "user", "content": prompt},
        ],
        response_format={"type": "json_object"},
        temperature=0.0,
    )

    # Parse the JSON response into our Pydantic model
    try:
        result_dict = json.loads(response.choices[0].message.content)
        user_info = UserInfo(**result_dict)
        user_data = user_info.model_dump()
    except json.JSONDecodeError as e:
        print(f"❌ Error parsing JSON response: {e}")
        # Fallback to default values in case of parsing error
        user_data = {"name": "Unknown", "email": "unknown@example.com", "age": None}
    except Exception as e:
        print(f"❌ Error creating UserInfo model: {e}")
        # Fallback to default values in case of model creation error
        user_data = {"name": "Unknown", "email": "unknown@example.com", "age": None}

    try:
        # Try to access age field and check if it's valid
        age = user_data["age"]
        if age is None:
            raise ValueError("Age is None")
        age_info = f"User is {age} years old"
        return age_info

    except (KeyError, TypeError, ValueError):
        print("❌ Age not available, using fallback info...")

        # Fallback to available information
        return f"User {user_data['name']} has email {user_data['email']}"


if __name__ == "__main__":
    result = resilient_intelligence(
        "My name is John Smith and my email is john@example.com"
    )
    print("Recovery Output:")
    print(result)
