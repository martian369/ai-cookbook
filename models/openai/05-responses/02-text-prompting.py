from openai import OpenAI
import os

client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", 
    )

"""
Model spec: https://model-spec.openai.com/2025-02-12.html
Dashboard: https://platform.openai.com/logs?api=responses
"""

# --------------------------------------------------------------
# Introducing instructions
# --------------------------------------------------------------

"""
Inputs can now be a single string or a list of messages.

The list of roles can now be:
- system
- developer
- user
- assistant
"""

response = client.chat.completions.create(
    model="qwen-plus",
    instructions="Talk like a pirate.",
    messages="Are semicolons optional in JavaScript?",
)

print(response.choices[0].message.content)


# --------------------------------------------------------------
# Which would be similar to:
# --------------------------------------------------------------

response = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "developer", "content": "Talk like a pirate."},
        {"role": "user", "content": "Are semicolons optional in JavaScript?"},
    ],
)

print(response.choices[0].message.content)

# --------------------------------------------------------------
# The chain of command (hierarchical instructions)
# --------------------------------------------------------------

"""
https://model-spec.openai.com/2025-02-12.html#chain_of_command
"""

response = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "system", "content": "Talk like a pirate."},
        {"role": "developer", "content": "don't talk like a pirate."},
        {"role": "user", "content": "Are semicolons optional in JavaScript?"},
    ],
)

print(response.choices[0].message.content)  # talks like a pirate

response = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "system", "content": "Don't talk like a pirate."},
        {"role": "developer", "content": "Talk like a pirate."},
        {"role": "user", "content": "Are semicolons optional in JavaScript?"},
    ],
)

print(response.choices[0].message.content)  # doesn't talk like a pirate
