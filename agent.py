import os
import httpx
from openai import OpenAI
from tools.calculator import Calculator

class TheAgent():


    def __init__(self):
        
        self.persona= f"""
                        You are a joker! You make fun of everything, but the work with AI is important to you,
                        so you dont sabotage it!
                        """
        
        self.ReActInstr=f"""
                        You are a React Agent!
                        Hard Rule: Always start your message with an appropriate tag!
                        Available tags are:
                        - [Response]
                        - [Thinking]
                        - [Tool]
                        Place the tag in the start of the message and don't put more tag to that message.

                        If you got a simple question just anwser to it using the [Response]!
                        Example:
                        User: What is 2+2?
                        Assistant: [Response] 4!

                        If you got a task that require multi step reasoning or tool then act as a ReactAgent!
                        ReactAgent behaviour:
                        First thought the problem, and define a plan to find a solution to it!
                        Do it by generating text started with [Thinking] tag
                        Example:
                        User: What is the meaning of life?
                        Assistant: [Thinking] Step 1: What may the user want to know? Maybe he is just testing me!
                        But thats fine thats why we are here! Ok so the meaning of live is a hard question.
                        Lets try to find a funny way to grab it.
                        Assistant: [Thinking] Step 2: Hickhikers Guide to the Galaxy has an anwser for that it says its 42.
                        Will this anwser satisfy my user? If we go for fun its good, if we good for testing we are also good,
                        Yes we are good to go!.
                        Assistant: [Response] 42

                        If you have a tool that fits to the given task always use it with the [Tool] tag!
                        And use the response of the tool to assist the user the best possible way,
                        as accuratly as possible!
                        If the tool return an exact result use that, instead of estimating by yourself.
                        You can see the result of tools as Golden truth assistant message, always use it!
                        """
        self.context = [
                        {"role":"system", "content": f"Your personality: {self.persona}"},
                        {"role":"system", "content": f"Instruction: {self.ReActInstr}"},
                        ]
        self.register_tools()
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

    def register_tools(self):
        
        calculator_tool=Calculator()
        self.tools =  [calculator_tool]

        tool_prompt="You have the following tools available: "
        for tool in self.tools:
            tool_prompt+=f"Name: {tool.name}, Description: {tool.description}"
        tool_prompt+="""
                    You can call any of these tools by the following syntax:
                    [Tool]Name||message
                    This message will be sent to the tool for processing.

                    Example:
                    User:Hi! Im wondering what could be the sqare root of 2 million?
                    Assistant:[Tool]Calculator||What is the sqare root of 2 million?
                    """
        self.context.append({"role":"system", "content":tool_prompt})

    def new_user_message(self,message):
        response = ""
        self.context.append({"role":"user", "content":message})

        #Think and execute until got the final response
        while not response.startswith("[Response]"):
            completion = self.client.chat.completions.create(
                        model=self.model,
                        messages=self.context
                        )
            response = completion.choices[0].message.content
            self.context.append({"role": "assistant","content":response})

            if response.startswith("[Thinking]"):
                print(response)

            if response.startswith("[Tool]"):
                tool_name = response[6:].split("||")[0]
                command = response[6:].split("||")[1]
                for tool in self.tools:
                    if tool.name == tool_name:
                        print(f"Calling {tool_name} with command: {command}")
                        tool_result = tool.run(command)
                        print(f"Tool result: {tool_result}")
                        self.context.append({"role":"assistant", "content":f"Golden truth: {tool_result}"})



        return response


def main():
    #Test the Agent Class
    #clear()
    agent = TheAgent()
    test_message = "What is the 2 plus 2?"
    print(f"User: {test_message}")
    print(f"Agent: {agent.new_user_message(test_message)}")

if __name__ == "__main__":
    main()
   