from openai import OpenAI
import os

client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", 
    )

"""
https://platform.openai.com/docs/api-reference/responses
"""

# --------------------------------------------------------------
# Basic text example with the Chat Completions API
# --------------------------------------------------------------

response = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {
            "role": "user",
            "content": "Write a one-sentence bedtime story about a unicorn.",
        }
    ],
)

print(response.choices[0].message.content)


# --------------------------------------------------------------
# Basic text example with the Responses API
# --------------------------------------------------------------

response = client.chat.completions.create(
    model="qwen-plus", messages="Write a one-sentence bedtime story about a unicorn."
)

print(response.choices[0].message.content)

# --------------------------------------------------------------
# Image example
# --------------------------------------------------------------

response = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "user", "content": "what teams are playing in this image?"},
        {
            "role": "user",
            "content": [
                {
                    "type": "input_image",
                    "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/3b/LeBron_James_Layup_%28Cleveland_vs_Brooklyn_2018%29.jpg",
                }
            ],
        },
    ],
)

print(response.choices[0].message.content)

# --------------------------------------------------------------
# Streaming
# --------------------------------------------------------------

stream = client.chat.completions.create(
    model="qwen-plus",
    messages="Say 'double bubble bath' ten times fast.",
    stream=True,
)

# Store chunks in a list
text_chunks = []

for event in stream:
    if hasattr(event, "type") and "text.delta" in event.type:
        text_chunks.append(event.delta)
        print(event.delta, end="", flush=True)
