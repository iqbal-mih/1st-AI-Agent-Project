import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()   # Load .env file

model = os.getenv("model")
api_key = os.getenv("api_key")
base_url = os.getenv("base_url")

if not model:
    raise ValueError("Missing 'model' in .env file")
if not api_key:
    raise ValueError("Missing 'api_key' in .env file")

llm = ChatOpenAI(
    model=model,
    api_key=api_key,
    base_url=base_url,
)
# Prompt Template
prompt = PromptTemplate(
    input_variables=["topic", "language"],
    template="""
You are an expert LinkedIn content writer.

Write a professional, engaging LinkedIn post on the topic: "{topic}"
The post must be written fully in: {language}

Requirements:
- Tone: professional, inspiring, LinkedIn-style
- Structure: 2–4 short paragraphs
- Include 1–2 relevant hashtags
- Avoid emojis unless culturally appropriate

Return only the final post.
"""
)

# Combine prompt + LLM
chain = prompt | llm

def generate_post(topic, language):
    response = chain.invoke({"topic": topic, "language": language})
    return response.content    # FIXED ✔

# Demo
if __name__ == "__main__":
    topic = input("Enter Post Topic: ")
    language = input("Enter Language (e.g., English, Bengali, Spanish): ")

    post = generate_post(topic, language)
    print("\nGenerated LinkedIn Post:\n")
    print(post)
