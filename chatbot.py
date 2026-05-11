import os
from dotenv import load_dotenv
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential

load_dotenv()

endpoint = "https://models.github.ai/inference"
model = "gpt-4o"
token = os.getenv("GITHUB_TOKEN")

if not token or token == "your_github_token_here":
    print("Error: GITHUB_TOKEN is missing or not set in the .env file.")
    print("Please add your GitHub Personal Access Token to the .env file.")
    exit(1)

client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

response = client.complete(
    messages=[
        SystemMessage("You are a helpful assistant."),
        UserMessage("What is the capital of France?"),
    ],
    model=model
)

print(response.choices[0].message.content)

