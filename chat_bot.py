import os
from dotenv import load_dotenv
from openai import OpenAI
from transformers import AutoTokenizer
import time

load_dotenv()

INPUT_COST_PER_1M = 0.075
OUTPUT_COST_PER_1M = 0.30


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1",
        )
        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are a good, helpful AI named Varsh AI. "
                    "Give short answers to questions and greet the user at the start of the conversation."
                ),
            }
        ]
        self.tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3-8B")
        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0
    def trim_messages(self,max_size=4):
        if len(self.messages) < max_size:
            return
        system_msgs=[m for m in self.messages if m['role'] == 'system']
        other_msgs=[m for m in self.messages if['role'] != 'system']

        trimmed_msgs = other_msgs[-max_size:]

        self.messages=[*system_msgs,*trimmed_msgs]




    def bot(self, message: str) -> str:
        self.messages.append({"role": "user", "content": message})

        stream = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages,
            stream=True,
            stream_options={"include_usage": True},
        )

        response_text = ""
        for chunk in stream:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end="", flush=True)
                    time.sleep(0.05)
                    response_text += delta

            # usage = getattr(chunk, "usage", None)
            # if usage is None and getattr(chunk, "x_groq", None) is not None:
            #      usage = getattr(chunk.x_groq, "usage", None)
            
            if chunk.usage:
                self.total_tokens += chunk.usage.total_tokens 
                self.input_tokens += chunk.usage.prompt_tokens 
                self.output_tokens += chunk.usage.completion_tokens 

        print()
        self.messages.append({"role": "assistant", "content": response_text})
        self.trim_messages()
        return response_text

    def chat(self):
        while True:
            user_input = input("user (type x to terminate): ").strip()

            if user_input.lower() == "x":
                print("Nice chatting with you")
                break

            token_count = len(self.tokenizer.encode(user_input))
            if token_count > 15:
                print(f"Token limit exceeded ({token_count} > 15). Try again with a shorter message.")
                continue

            print(f"[Input tokens: {token_count}]")
            self.bot(user_input)

    def report(self):
        for message in self.messages:
            print(message)
        cost = (
            self.input_tokens * INPUT_COST_PER_1M + self.output_tokens * OUTPUT_COST_PER_1M
        ) / 1_000_000
        print(f"Consumed tokens: {self.total_tokens} (in: {self.input_tokens}, out: {self.output_tokens})")
        print(f"Estimated cost: ${cost:.8f}")


def main():
    bot = ChatBot()
    bot.chat()
    bot.report()


if __name__ == "__main__":
    main()