import os
import httpx
import math
from openai import OpenAI



class Tool:
    def __init__(self):
        
        try:
            self.OPENROUTER_API_KEY = os.environ["OPENROUTER_API_KEY"]
        except Exception as e:
            print(e)
            print("Set OPENROUTER_API_KEY env varible!")
            exit()

        self.model = "openai/gpt-4.1-nano"
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=self.OPENROUTER_API_KEY,
            http_client=httpx.Client(http2=True)
            )
        
        self.context = [
                        {"role":"system", "content": """You are the ear of a calculator tool.
                                                        You recieve a free text about calculation,
                                                        and turn it into an operation!
                                                        Supported operations are:
                                                        +,-,*,/,^,sqrt
                                                        
                                                        Examples:
                                                        Input: Im wondering what is six times 43, hmm.
                                                        Response: 6|*|43

                                                        Input: What is the square root of 2 million?
                                                        Response: sqrt|2000000

                                                        Always follow this syntax exactly!!!
                                                        """},
                        ]


class Calculator(Tool):
    def __init__(self):
        super().__init__()
        self.name="Scientific Calculator"
        self.description="This is a calculator tool, that can be used for non-trivial mathematical operations!"

    def run(self, command):
       
        self.context.append({"role":"user", "content":command})

        completion = self.client.chat.completions.create(
                        model=self.model,
                        messages=self.context
                        )
        response = completion.choices[0].message.content
        commands = response.split("|")
        
        if commands[0]=='sqrt':
            assert len(commands)==2
            assert commands[1].isnumeric()
            return f"Result is exactly: {math.sqrt(int(commands[1]))}"
        
        if len(commands==2):
            assert commands[0].isnumeric()
            assert commands[2].isnumeric()
            operation = commands[1]
            if operation== '+':
                return f"Result is exactly: {commands[0]+commands[2]}"
            if operation=='-':
                return f"Result is exactly: {commands[0]+commands[2]}"
            if operation=="*":
                return f"Result is exactly: {commands[0]*commands[2]}"
            if operation=="/":
                return f"Result is exactly: {commands[0]+commands[2]}"
            if operation== "^":
                return f"Result is exactly: {commands[0]**commands[2]}"

        return "Hát ezt paszolom:S"