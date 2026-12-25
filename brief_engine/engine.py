from core.llm_interface import LLM_Interface
from brief_engine.models import ParsedRequest

class BriefEngine:
    def __init__(self):
        # needs Store, logging , llm_interface
        self.llm_interface = LLM_Interface()
        
    def run(self, prompt, user_footage, reference_material):
        # load system prompt for Brief Engine.
        system_prompt_path = "brief_engine\\prompts\\system_prompt.md"
        with open(system_prompt_path, "r") as f:
            system_prompt = f.read()
        parsed_prompt = self.read_request(prompt,system_prompt)
        print(parsed_prompt)

    def read_request(self, user_prompt, system_prompt):
        read_request_prompt_path = "brief_engine\\prompts\\read_request.md"
        with open(read_request_prompt_path, "r") as f:
            read_request_prompt = f.read()
        prompt = f"{system_prompt}\n\n{read_request_prompt}\n\nUser Prompt: {user_prompt}"
        parsed_prompt = self.llm_interface.ask_ai(prompt, thinking_level="medium")
        parsed = ParsedRequest.model_validate_json(parsed_prompt)

        return parsed
