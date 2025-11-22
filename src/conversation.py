from openai_harmony import (
    Conversation,
    Message,
    ReasoningEffort,
    Role,
    SystemContent,
)


def start_conversation() -> Conversation:
    conversation = Conversation.from_messages(
        [
            Message.from_role_and_content(
                role=Role.SYSTEM,
                content=SystemContent.new().with_reasoning_effort(ReasoningEffort.LOW),
            )
        ]
    )
    return conversation