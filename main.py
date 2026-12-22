import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

from tool import TOOLS, toolCall
from Utilities.utilities import log
from Utilities.stream_llm import stream_resp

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
    response, tool_calls = stream_resp(message) #only message bcz it returns massive data in json

    #limiting tool calls
    for _ in range(10):

        if not tool_calls:
            break

        #logs
        log(f"🤖{_+1}. model requested {len(tool_calls)} tool calls")

        #appending only required info what llm asks for
        message.append({
            "role": "assistant",
            "tool_calls": [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in tool_calls
            ],
        })

        for calls in tool_calls:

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
        response, tool_calls = stream_resp(message)
    #limit handling
    else:
        if tool_calls:
            message.append({
                "role": "assistant",
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments,
                        },
                    }
                    for tc in tool_calls
                ],
            })
            for calls in tool_calls:
                message.append({
                    "role": "tool",
                    "tool_call_id": calls.id,
                    "content": "Tool calling limit exceeded. Tool not executed."
                })
    #appending for history
    message.append(
        {
            "role": "assistant",
            "content": response
        }
    )