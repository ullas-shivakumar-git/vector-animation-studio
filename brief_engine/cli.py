from brief_engine.engine import BriefEngine
prompt = input("Enter your prompt: ")
brief_engine = BriefEngine()
brief_engine.run(prompt, user_footage=None, reference_material=None)
