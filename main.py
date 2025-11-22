import logging
from fastapi import FastAPI
from openai_harmony import (
    HarmonyEncodingName,
    load_harmony_encoding,
    Message,
    Role,    
)

from app.startup import ensure_model_is_downloaded
from src.client import client
from src.config import llm_model
from src.conversation import start_conversation


logging.basicConfig()
logging.getLogger().setLevel(logging.INFO)

# Run app
app = FastAPI()

# Start a conversation when running the APP
conversation = start_conversation()

encoder = load_harmony_encoding(HarmonyEncodingName.HARMONY_GPT_OSS)

@app.get("/{message}")
def converse(message: str):
    user_input = message
    logging.info(f"User message: {user_input}")
    conversation.messages.append(
        Message.from_role_and_content(
            role=Role.USER,
            content=user_input,
        )
    )

    # Parse the conversation in Harmony format
    tokens = encoder.render_conversation_for_completion(conversation, Role.ASSISTANT)
    parsed = encoder.decode(tokens, Role.ASSISTANT)

    # Get response
    response = client.chat.completions.create(
        model=llm_model,
        messages=[{"role": "user", "content": parsed}],
    )
    response = response.choices[0].message.content
    logging.info(f"Assistant message: {response}")

    # Store response in conversation and return
    conversation.messages.append(
        Message.from_role_and_content(
            role=Role.ASSISTANT,
            content=str(response),
        )
    )
    return {"response": response}