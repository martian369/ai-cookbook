"""
Control: Provides deterministic decision-making and process flow control.
This component handles if/then logic, routing based on conditions, and process orchestration for predictable behavior.
"""

from openai import OpenAI
import os
import json
from pydantic import BaseModel
from typing import Literal


class IntentClassification(BaseModel):
    intent: Literal["question", "request", "complaint"]
    confidence: float
    reasoning: str


def route_based_on_intent(user_input: str) -> tuple[str, IntentClassification]:
    client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", 
    )
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=[
            {
                "role": "system",
                "content": "Classify user input into one of three categories: question, request, or complaint. Provide your reasoning and confidence level as a JSON object with the following schema: {\"intent\": string, \"confidence\": number, \"reasoning\": string}",
            },
            {"role": "user", "content": user_input},
        ],
        response_format={"type": "json_object"}
    )

    # Parse the JSON response into our Pydantic model
    try:
        result_dict = json.loads(response.choices[0].message.content)
        classification = IntentClassification(**result_dict)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON response: {e}")
        # Create a default classification in case of error
        classification = IntentClassification(
            intent="question",
            confidence=0.5,
            reasoning="Default classification due to JSON parsing error"
        )
    except Exception as e:
        print(f"Error creating IntentClassification: {e}")
        # Create a default classification in case of error
        classification = IntentClassification(
            intent="question",
            confidence=0.5,
            reasoning="Default classification due to unexpected error"
        )
    intent = classification.intent

    if intent == "question":
        result = answer_question(user_input)
    elif intent == "request":
        result = process_request(user_input)
    elif intent == "complaint":
        result = handle_complaint(user_input)
    else:
        result = "I'm not sure how to help with that."

    return result, classification


def answer_question(question: str) -> str:
    client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),  
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1", 
    )
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=[
            {"role": "user", "content": f"Answer this question: {question}"}
        ]
    )
    return response.choices[0].message.content


def process_request(request: str) -> str:
    return f"Processing your request: {request}"


def handle_complaint(complaint: str) -> str:
    return f"I understand your concern about: {complaint}. Let me escalate this."


if __name__ == "__main__":
    # Test different types of inputs
    test_inputs = [
        "What is machine learning?",
        "Please schedule a meeting for tomorrow",
        "I'm unhappy with the service quality",
    ]

    for user_input in test_inputs:
        print(f"\nInput: {user_input}")
        result, classification = route_based_on_intent(user_input)
        print(
            f"Intent: {classification.intent} (confidence: {classification.confidence})"
        )
        print(f"Reasoning: {classification.reasoning}")
        print(f"Response: {result}")
