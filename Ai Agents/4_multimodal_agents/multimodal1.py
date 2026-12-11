
from dotenv import load_dotenv
import base64
import requests
from pathlib import Path
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv()

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0
)

image_url = "https://www.nycgovparks.org/pagefiles/171/chipmunk-closeup__6193c1a2c7163.jpeg"

# Download the image to your computer
response = requests.get(image_url, timeout=30)
response.raise_for_status()

# Encode the downloaded image
base64_image = base64.b64encode(response.content).decode("utf-8")

# Send the actual image to the vision model
message = HumanMessage(
    content=[
        {
            "type": "text",
            "text": "Which animal is in this image? Print only the name of the animal."
        },
        {
            "type": "image_url",
            "image_url": {
                "url": f"data:image/jpeg;base64,{base64_image}"
            }
        }
    ]
)

result = llm.invoke([message])

print(result.content)
