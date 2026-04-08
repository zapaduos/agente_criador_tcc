from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from dataclasses import dataclass
from enum import Enum

class ModelType(Enum):
    PHI_3_1_MINI = "phi-3.1-mini-4k"
    NUSTRACK_7B = "nustrak-7b-instruction"
    LLAMA_3_1_8B = "llama-3.1-8b"
    LLAMA_3_2_3B = "llama-3.2-3b"
    QWEN_25_CODER = "qwen2.5-coder"

@dataclass
class AgentContext:
    """Contexto compartilhado entre agentes"""
    previous_outputs: Dict[str, Any]
    tcc_structure: Dict[str, Any]
    metrics_data: Optional[Dict] = None
    risks: Optional[list] = None

class BaseAgent(ABC):
    """Classe base abstrata para todos os agentes"""
    
    def __init__(self, llm_client, model_type: ModelType, name: str):
        self.llm_client = llm_client
        self.model_type = model_type
        self.name = name
        self.context = None
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Retorna o prompt de sistema específico do agente"""
        pass
    
    @abstractmethod
    async def execute(self, input_data: Dict[str, Any], context: AgentContext) -> Dict[str, Any]:
        """Executa a tarefa principal do agente"""
        pass
    
    async def _call_llm(self, user_prompt: str, temperature: float = 0.7) -> str:
        """Chamada padronizada ao LLM"""
        return await self.llm_client.generate(
            model=self.model_type.value,
            system_prompt=self.get_system_prompt(),
            user_prompt=user_prompt,
            temperature=temperature
        )
    
    def _save_output(self, output: Any, filename: str):
        """Salva output do agente"""
        # Implementação de save
        pass