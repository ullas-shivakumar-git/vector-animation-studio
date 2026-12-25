import os
from dotenv import load_dotenv
from groq import Groq
from brief_engine.models import ParsedRequest

load_dotenv()  # reads .env from the current folder or a parent into os.environ

class LLM_Interface:
    def __init__ (self):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


    def ask_ai(self,prompt, thinking_level):
        chat_completion = self.client.chat.completions.create(
                        messages=[
                                        {
                                            "role": "user",
                                            "content": prompt,
                                        }
                                ],
                        model="qwen/qwen3.8-27b",
                        reasoning_effort=thinking_level,
                        response_format={
                                "type": "json_schema",
                                "json_schema": {
                                    "name": "parsed_request",
                                    "strict": True,
                                    "schema": ParsedRequest.model_json_schema(),
                                },
                            }
                        )

        return chat_completion.choices[0].message.content

    def choose_model(self,prompt , model_level):
        pass
