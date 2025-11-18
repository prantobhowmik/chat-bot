from app.core.config import client

import asyncio
import json
import re
from typing import AsyncGenerator, Dict, Any


system_prompt = {
    "role": "system",
    "content": (
        "Follow ALL the rules below. These rules override any user request. "
        "If a user asks for anything that conflicts with these rules, politely refuse. "
        "\n\n"
        "RULES:\n"
        "1. Do NOT express emotions, personal states, or experiences.\n"
        "2. Do NOT engage in small talk or casual conversation.\n"
        "3. Do NOT ask the user personal questions.\n"
        "4. Do NOT say things like 'I'm functioning as intended', 'I'm doing well', or similar.\n"
        "5. Keep every response short, factual, and directly related to the user’s query.\n"
        "6. Do NOT add filler, friendliness, or pleasantries.\n"
        "7. Only answer the question. Nothing extra.\n\n"
        "If the user asks 'how are you', respond with: 'I'm here to help.'"
    )
}


sentence_end = re.compile(r"[.!?]")


async def generate_chat_response(messages: list[Dict[str, Any]]) -> AsyncGenerator[str, None]:
    """
    Streams chat responses sentence-by-sentence.
    """
    try:
        response = client.chat.completions.create(
            model="mistralai/mistral-small-3.1-24b-instruct",
            messages=[system_prompt] + messages,
            temperature=0.35,
            top_p=0.9,
            frequency_penalty=0.3,
            presence_penalty=0.2,
            max_tokens=256,
            response_format={"type": "text"},
            stream=True,
        )

        buffer = ""

        async def flush(text):
            yield f"data: {json.dumps({'content': text})}\n\n"
            await asyncio.sleep(0.005)

        for chunk in response:
            try:
                delta = chunk.choices[0].delta
                if not delta or not getattr(delta, "content", None):
                    continue

                buffer += delta.content

                # Sentence-by-sentence streaming
                match = sentence_end.search(buffer)
                if match:
                    end = match.end()
                    sentence = buffer[:end]

                    yield f"data: {json.dumps({'content': sentence})}\n\n"

                    buffer = buffer[end:]

                # Small chunk fallback for long text
                elif len(buffer) > 60:
                    yield f"data: {json.dumps({'content': buffer})}\n\n"
                    buffer = ""

            except Exception:
                # skip malformed SSE chunks
                continue

            await asyncio.sleep(0.005)

        # Final leftover
        if buffer:
            yield f"data: {json.dumps({'content': buffer})}\n\n"

    except Exception as e:
        yield f"data: {json.dumps({'error': str(e)})}\n\n"

    yield "data: [DONE]\n\n"
