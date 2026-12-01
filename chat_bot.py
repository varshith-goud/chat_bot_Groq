

from dotenv import load_dotenv
import os
import tiktoken
from openai import OpenAI
from transformers import AutoTokenizer

load_dotenv()


class ChatBot:
   def __init__(self):
       self.llm=OpenAI(
       api_key=os.getenv('GROQ_API_KEY'),
       base_url='https://api.groq.com/openai/v1'

        )
       self.messages=[{
       'role':'system',
       'content':'You are a good helpful ai , your name is varsh ai and give a short answer for my questions and great me when i start a convo'
       }]

       self.total_tokens=0
       self.input_tokens=0
       self.output_tokens=0

   def bot(self,message):
         
          self.messages.append({
          'role':'user',
          'content':message
          })
          response=self.llm.chat.completions.create(
          model="openai/gpt-oss-20b",
          messages=self.messages,
        
          )

          response_text= response.choices[0].message.content
     
          self.messages.append({
         'role':'assistant',
         'content':response_text
          })
          self.total_tokens+=response.usage.total_tokens
          self.input_tokens+=response.usage.prompt_tokens
          self.output_tokens+=response.usage.completion_tokens
          return response_text



   def chat(self):
    encoding=AutoTokenizer.from_pretrained('meta-llama/Meta-Llama-3-8B')
    while True:
           user_input=input("user : (type x to terminate) : ").strip().lower()

           if user_input =='x':
               print("Nice chatting with you")
               break
           token_count=len(encoding.encode(user_input))
           if token_count > 5:
               print("Token exceeded try again with shorter one") 
               continue
           answer=self.bot(user_input)
           print(token_count)
           
           print(f"Bot: {answer}")
           
   def report(self):
        for message in self.messages:
            print(message)
        print(f"consumed token:{self.total_tokens}")
        print(f"${(self.input_tokens *0.05 + self.output_tokens*0.08)/1_000_000}")

def main():
    bot=ChatBot()
    bot.chat()
    bot.report()





if __name__ == '__main__':
    main()
