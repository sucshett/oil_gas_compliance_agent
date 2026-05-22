import anthropic
from dotenv import load_dotenv

# Load your secret API key
load_dotenv()

# Connect to Claude
client = anthropic.Anthropic()

# Send your first message to Claude
message = client.messages.create(
    model="claude-opus-4-5",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Hello! I am building an Oil & Gas compliance agent. Can you confirm you are ready to help?"
        }
    ]
)

# Print Claude's response
print(message.content[0].text)