from app.core.config import client

import asyncio
import json
import re
from typing import AsyncGenerator, Dict, Any


system_prompt = {
    "role": "system",
    "content": (
        "You are a helpful, fast, and concise AI assistant. "
        "Respond naturally, use markdown formatting when needed, "
        "and prefer short, to-the-point answers."
    )
}


async def generate_chat_response(messages: list[Dict[str, Any]]) -> AsyncGenerator[str, None]:
    """
    Streams chat responses from the model as server-sent events.
    """
    response = client.chat.completions.create(
        model="mistralai/mistral-small-3.1-24b-instruct",
        messages=[system_prompt] + messages,
        temperature=0.65,
        top_p=0.9,
        frequency_penalty=0.3,
        presence_penalty=0.2,
        stream=True,
    )
    buffer = ""
    sentence_end = re.compile(r'([.!?])')
    for chunk in response:
        delta = chunk.choices[0].delta
        if delta and hasattr(delta, "content") and delta.content:
            buffer += delta.content
            # Count sentences and check for paragraph breaks
            sentences = list(sentence_end.finditer(buffer))
            while len(sentences) >= 2 or "\n\n" in buffer:
                if "\n\n" in buffer:
                    idx = buffer.index("\n\n") + 2
                else:
                    idx = sentences[1].end()
                to_send = buffer[:idx]
                yield f"data: {json.dumps({'content': to_send})}\n\n"
                buffer = buffer[idx:]
                sentences = list(sentence_end.finditer(buffer))
            await asyncio.sleep(0.01)
    if buffer:
        yield f"data: {json.dumps({'content': buffer})}\n\n"
    yield "data: [DONE]\n\n"


