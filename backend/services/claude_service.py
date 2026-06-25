import os
from anthropic import Anthropic

client = Anthropic(api_key=os.getenv('CLAUDE_API_KEY'))

def suggest_sections(narrative: str) -> dict:
    """
    Build a prompt and call Anthropic.
    """
    response = client.messages.create(
        model='claude-sonnet-4-6',
        system="You are an Indian criminal law assistant.",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": f"Analyze this FIR narrative: {narrative}"}
                ]
            }
        ]
    )
    # Extract the JSON from response
    return response.content[0].text
