from functools import lru_cache
from typing import List
from fastapi import HTTPException
from openai import OpenAI, APIConnectionError, APIStatusError, RateLimitError, NotFoundError

from app.config import get_settings

SYSTEM_PROMPT = 'Ты - ассистент, который отвечает на вопросы коротко и правильно. Ничего не придумывай.'

class LLMService:
    def __init__(self, client: OpenAI, model: str):
        self.client = client
        self.model = model
        
    def chat(self, messages: List[dict]) -> str:
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{ "role": "system", "content": SYSTEM_PROMPT}] + messages,
                max_tokens=1500
            )
        except RateLimitError as e:
            raise HTTPException(429, f'Лимит запросов модели, попробуйте позже: {e}')
        except APIStatusError as e:
            raise HTTPException(e.status_code, f'Ошибка модели: {e}')
        except APIConnectionError as e:
            raise HTTPException(503, f'Ошибка соединения с моделью: {e}')
        except NotFoundError as e:
            raise HTTPException(404, f'Модель не найдена: {e}')
        except Exception as e:
            raise HTTPException(500, f'Неизвестная ошибка: {e}')
        
        return response.choices[0].message.content or ''

@lru_cache
def get_llm_service() -> LLMService:
    setting = get_settings()
    client = OpenAI(
        api_key=setting.llm_api_key,
        base_url=setting.llm_url,
        timeout=60,
        max_retries=1
    )
    return LLMService(client, setting.llm_model)