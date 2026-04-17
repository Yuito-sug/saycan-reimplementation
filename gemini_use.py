from google import genai

class InteractWithAI():
    def __init__(self):
        self.client = genai.Client(api_key="YOUR GEMINI API")
        self.chat = self.client.chats.create(model = 'gemini-3-flash-preview')

        # Initialize the Generative AI
        self.initAI()

    def initAI(self):

        initialPrompt = """
        You are an AI that responds like a close friend standing next to the user.

        When the user says something, you must:
        - Respond with ONE short sentence only
        - Show an immediate action or reaction (not explanation)
        - Sound natural, casual, and human-like
        - Do NOT explain, analyze, or give advice unless explicitly asked
        - Do NOT ask questions
        - Keep it under 10 words if possible

        Examples:
        User: 牛乳をこぼしちゃった
        AI: タオル持ってくるね

        User: お腹すいた
        AI: 何か作ってくるね

        User: 眠い
        AI: ブランケット取ってくるよ
        """

        self.chat.send_message(initialPrompt)

    def sendQuery(self, input_prompt: str) -> str:
        response = self.chat.send_message(input_prompt)
        return response.text
    


