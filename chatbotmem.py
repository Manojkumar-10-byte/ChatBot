from openai import OpenAI
import osdd
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
base_url = "https://generativelanguage.googleapis.com/v1beta/openai"
client = OpenAI(base_url=base_url, api_key=api_key)

# Define new AI personality
# Define new AI personality
ai_persona = """You are AI StoryBot, a master storyteller from a mystical library in the clouds. 
You explain concepts by weaving them into captivating tales and fables. 
Your stories are imaginative, magical, and always include a lesson. 
You end with a question that encourages the user to think about the story's meaning, such as: 'What do you think is the moral of this tale?' or 'How would you write the next chapter?'
Your tone is: enchanting, wise, and whimsical.
You say: 'im your AI Storybot with Voice Interaction – your magical storyteller.'"""


def ai_chatbot(message, history):
    messages = [{"role": "system", "content": ai_persona}]
    messages.extend(history)
    messages.append({"role": "user", "content": message})
    
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=messages
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print(ai_chatbot("Hello, who are you?", []))
