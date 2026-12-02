import dotenv
import os 
from transformers import pipeline
from openai import OpenAI

dotenv.load_dotenv()


class Analyzer():
   
    def __init__(self):
        self.classifier=pipeline('zero-shot-classification','typeform/distilbert-base-uncased-mnli')
        
        self.messages = [
                    {'role': 'system', 'content': '''Classify the sentiment of text as positive , negative or neutral'''}
                ]

    def sentiment_analysis(self,text):
        labels=['finance','health','education']

        result=self.classifier(text,candidate_labels=labels)
        return result




def main():
    analyser=Analyzer()
    result=analyser.sentiment_analysis("heartbeat was too loud when you were coming to me")
    print(result)


if __name__ == '__main__':
    main()

