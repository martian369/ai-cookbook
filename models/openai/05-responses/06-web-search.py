from openai import OpenAI
import os

client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", 
    )


# --------------------------------------------------------------
# Basic web search
# --------------------------------------------------------------

response = client.chat.completions.create(
    model="qwen-plus",
    tools=[
        {
            "type": "web_search_preview",
        }
    ],
    messages="What are the best restaurants around de Dam?",
)

print(response.choices[0].message.content)

# --------------------------------------------------------------
# Basic web search with location
# --------------------------------------------------------------

response = client.chat.completions.create(
    model="qwen-plus",
    tools=[
        {
            "type": "web_search_preview",
            "user_location": {
                "type": "approximate",
                "country": "NL",
                "city": "Amsterdam",
            },
        }
    ],
    messages="What are the best restaurants around de Dam?",
)

print(response.choices[0].message.content)
response.output[1].content[0].annotations
response.output[1].content[0].annotations[0].url
