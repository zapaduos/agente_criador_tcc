import aiohttp
import asyncio
from typing import Optional, Dict, Any
from dataclasses import dataclass

@dataclass
class LLMConfig:
    base_url: str = "http://localhost:1234/v1"
    timeout: int = 120
    max_retries: int = 3

class LMStudioClient:
    """Cliente assíncrono para LM Studio API (formato OpenAI)"""
    
    def __init__(self, config: Optional[LLMConfig] = None):
        self.config = config or LLMConfig()
        self._session = None
    
    async def _get_session(self):
        if self._session is None:
            self._session = aiohttp.ClientSession()
        return self._session
    
    async def generate(
        self,
        model: str,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 4096
    ) -> str:
        """Gera resposta usando LM Studio"""
        
        # Mapeamento de modelos para LM Studio
        model_mapping = {
            "phi-3.1-mini-4k": "phi-3.1-mini-4k",
            "nustrak-7b-instruction": "nustrak-7b-instruction",
            "llama-3.1-8b": "llama-3.1-8b",
            "llama-3.2-3b": "llama-3.2-3b",
            "qwen2.5-coder": "qwen2.5-coder"
        }
        
        actual_model = model_mapping.get(model, model)
        
        payload = {
            "model": actual_model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": False
        }
        
        session = await self._get_session()
        
        for attempt in range(self.config.max_retries):
            try:
                async with session.post(
                    f"{self.config.base_url}/chat/completions",
                    json=payload,
                    timeout=aiohttp.ClientTimeout(total=self.config.timeout)
                ) as response:
                    result = await response.json()
                    return result["choices"][0]["message"]["content"]
            except Exception as e:
                if attempt == self.config.max_retries - 1:
                    raise
                await asyncio.sleep(2 ** attempt)
        
        return ""
    
    async def close(self):
        if self._session:
            await self._session.close()