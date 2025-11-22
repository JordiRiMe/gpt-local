from openai import OpenAI
from openai_harmony import (
    Conversation,
    HarmonyEncodingName,
    Message,
    Role,
    SystemContent,
    load_harmony_encoding,
    ReasoningEffort
)

from src.config import BASE_URL


encoder = load_harmony_encoding(HarmonyEncodingName.HARMONY_GPT_OSS)

client = OpenAI(
    base_url=BASE_URL,
    api_key="ollama",
)

conversation = Conversation.from_messages(
    [
        Message.from_role_and_content(
            role=Role.SYSTEM,
            content=SystemContent.new().with_reasoning_effort(ReasoningEffort.LOW),
        )
    ]
)
