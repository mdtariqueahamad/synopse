import os
from dotenv import load_dotenv
load_dotenv()
from types import SimpleNamespace

from openai import OpenAI
from tool import TOOLS


client = OpenAI(
    base_url = os.getenv("url"),
    api_key = os.getenv("apiKey")
)

def stream_resp(messages):

    calls = {}
    content = ""
    call = []

    try:

        stream = client.chat.completions.create(
            model = os.getenv("model"),
            messages = messages,
            stream = True,
            tools = TOOLS
        )

        print("Assistant:", end="", flush = True)
        for chunks in stream:

            delta = chunks.choices[0].delta

            for tc in (delta.tool_calls or []):
                obj = calls.setdefault(
                    tc.index,
                    SimpleNamespace(id = None, function = SimpleNamespace(
                        name = "",
                        arguments = ""
                    ))
                )

                if tc.id:
                    obj.id = tc.id
                if tc.function and tc.function.name:
                    obj.function.name += tc.function.name
                if tc.function and tc.function.arguments:
                    obj.function.arguments += tc.function.arguments

            content += delta.content or ""
            print(delta.content or "", end="", flush = True)

    except KeyboardInterrupt:
        print("\nStopped.")

    call = [calls[i] for i in sorted(calls)]

    print()

    return content or None, call or None
