import os
from fastapi import HTTPException
from openai import AsyncOpenAI, RateLimitError

async def get_ai_response(prompt: str, language: str = "Python"):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="AI API key is not configured"
        )

    try:
        async with AsyncOpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1"
        ) as client:

            response = await client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert AI coding assistant."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            return {
                "response": response.choices[0].message.content
            }

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI usage limit reached. Please try again later."
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable"
        )
