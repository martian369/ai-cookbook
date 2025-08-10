from openai import OpenAI
import os

client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", 
    )

"""
https://platform.openai.com/docs/guides/conversation-state?api-mode=responses
"""

# --------------------------------------------------------------
# Manual conversation state
# --------------------------------------------------------------

response = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "user", "content": "knock knock."},
        {"role": "assistant", "content": "Who's there?"},
        {"role": "user", "content": "Orange."},
    ],
)

print(response.choices[0].message.content)

# --------------------------------------------------------------
# Dynamic conversation state
# --------------------------------------------------------------


history = [{"role": "user", "content": "tell me a joke"}]

response = client.chat.completions.create(model="qwen-plus", messages=history, store=False)

print(response.choices[0].message.content)

# Add the response to the conversation
history += [
    {"role": output.role, "content": output.content} for output in response.output
]

history.append({"role": "user", "content": "tell me another"})

second_response = client.chat.completions.create(
    model="qwen-plus", messages=history, store=False
)

print(second_response.choices[0].message.content)

# --------------------------------------------------------------
# OpenAI APIs for conversation state (default is to store)
# --------------------------------------------------------------

response = client.chat.completions.create(
    model="qwen-plus",
    messages="tell me a joke",
)
print(response.choices[0].message.content)

second_response = client.chat.completions.create(
    model="qwen-plus",
    previous_response_id=response.id,
    messages=[{"role": "user", "content": "explain why this is funny."}],
)
print(second_response.choices[0].message.content)
