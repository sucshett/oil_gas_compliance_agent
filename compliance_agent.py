import anthropic
from dotenv import load_dotenv

# Load your secret API key
load_dotenv()

# Connect to Claude
client = anthropic.Anthropic()

# Send a message to Claude
message = client.messages.create(
    model="claude-opus-4-5",
    max_tokens=1024,
    system="You are an expert Oil and Gas compliance officer. \
            You help companies follow EPA, PHMSA and OSHA regulations. \
            You are precise, professional and always highlight risks.",
    messages=[
        {
            "role": "user",
            "content": "What are the top 3 EPA regulations \
                        that Oil and Gas companies must comply with?"
        }
    ]
)

# Print Claude's response
print(message.content[0].text)