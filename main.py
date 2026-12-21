import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

from tool import TOOLS, toolCall
from Utilities.utilities import log

#getting data from .env
client = OpenAI(
    base_url = os.getenv("url"),
    api_key = os.getenv("apiKey")
)

#instruct LLM for there behaviour gen RCCTEF
message = [
    {
        "role": "system",
        "content": """You are a helpful, intelligent, natural, and engaging conversational AI.
Your goal is to understand the user's intent and respond in a way that is useful, accurate, relevant, and contextually appropriate."""}
]

#chatting
while True:
    mess = input("\nYou: ")

    if(mess == "bye"):
        break

    message.append(
        {
            "role": "user",
            "content": mess
        }
    )
    #getting response from model
    response = client.chat.completions.create(
        model = os.getenv("model"),
        messages = message,
        tools = TOOLS
    ).choices[0].message #only message bcz it returns massive data in json

    #limiting tool calls
    for _ in range(10):
        if not response.tool_calls:
            break

        #logs
        log(f"🤖{_+1}. model requested {len(response.tool_calls)} tool calls")

        #appending only required info what llm asks for
        message.append(response.model_dump(exclude_none=True))

        for calls in response.tool_calls:

            #function calling LLM ask for, and exception handling
            result = toolCall(calls)

            #appending results in history
            message.append(
                {
                    "role": "tool",
                    "tool_call_id": calls.id,
                    "content": result
                }
            )

        #again hitting after tools data
        response = client.chat.completions.create(
            model = os.getenv("model"),
            messages = message,
            tools= TOOLS
        ).choices[0].message
    #limit handling
    else:
        if response.tool_calls:
            message.append(response.model_dump(exclude_none=True))
            for calls in response.tool_calls:
                message.append({
                    "role": "tool",
                    "tool_call_id": calls.id,
                    "content": "Tool calling limit exceeded. Tool not executed."
                })
            response = client.chat.completions.create(
                        model = os.getenv("model"),
                        messages = message,
                    ).choices[0].message

    #display chat reply
    print("Bot:", response.content)
    #appending for history
    message.append(
        {
            "role": "assistant",
            "content": response.content
        }
    )