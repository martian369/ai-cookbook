from openai import OpenAI
import os

client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", 
    )

"""
https://platform.openai.com/docs/guides/reasoning?api-mode=responses
"""

prompt = """
Write a bash script that takes a matrix represented as a string with 
format '[1,2],[3,4],[5,6]' and prints the transpose in the same format.
"""

response = client.chat.completions.create(
    model="o3-mini",
    reasoning={"effort": "medium"},
    messages=[{"role": "user", "content": prompt}],
)

print(response.choices[0].message.content)
