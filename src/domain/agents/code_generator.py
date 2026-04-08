from typing import Dict, Any
from .base_agent import BaseAgent, ModelType, AgentContext

class CodeGenerator(BaseAgent):
    """Agente que gera o código do case prático para validação do framework"""
    
    def __init__(self, llm_client):
        super().__init__(llm_client, ModelType.QWEN_25_CODER, "CodeGenerator")
    
    def get_system_prompt(self) -> str:
        return """Você é um engenheiro de software sênior especializado em Python.
        Você gera código limpo, documentado, testável e que segue boas práticas.
        
        O código deve:
        - Ser executável
        - Incluir type hints
        - Ter docstrings
        - Seguir PEP 8
        - Ser modular e reutilizável
        """
    
    async def execute(self, input_data: Dict[str, Any], context: AgentContext) -> Dict[str, Any]:
        """Gera o case completo para validação do framework"""
        
        framework = input_data.get("framework", {})
        metrics = input_data.get("metrics", {})
        
        code_artifacts = {
            "main_simulator": await self._generate_simulation_core(framework),
            "metrics_calculator": await self._generate_metrics_calculator(metrics),
            "ai_integration": await self._generate_ai_adapter(framework),
            "dashboard": await self._generate_dashboard(),
            "tests": await self._generate_tests(),
            "docker_compose": await self._generate_docker_config(),
            "requirements": await self._generate_requirements()
        }
        
        # Salva os arquivos gerados
        for name, code in code_artifacts.items():
            self._save_output(code, f"case_output/{name}.py" if name != "docker_compose" else f"case_output/{name}.yml")
        
        return code_artifacts
    
    async def _generate_simulation_core(self, framework: Dict) -> str:
        prompt = f"""
        Gere um simulador em Python para validar o seguinte framework de IA em desenvolvimento ágil:
        
        Framework: {framework}
        
        O simulador deve:
        1. Simular uma equipe ágil de 5-9 desenvolvedores
        2. Simular sprints de 2 semanas
        3. Integrar chamadas a LLM local (LM Studio)
        4. Coletar métricas DORA
        5. Calcular produtividade com e sem IA
        6. Gerar relatórios em CSV e JSON
        
        Gere o código completo com classes bem estruturadas.
        """
        return await self._call_llm(prompt, temperature=0.3)
    
    async def _generate_metrics_calculator(self, metrics: Dict) -> str:
        prompt = f"""
        Gere um calculador de métricas de engenharia de software:
        
        Métricas a implementar:
        - Lead Time for Changes
        - Deployment Frequency  
        - Change Failure Rate
        - Mean Time to Recovery
        - Bug reopen rate
        - Defect density
        - Cycle time
        - Story completion rate
        
        Implemente:
        1. Classe MetricsCalculator com métodos para cada métrica
        2. Estatísticas descritivas
        3. Teste de Wilcoxon para before/after
        4. Geração de gráficos com matplotlib
        
        Código completo e funcional.
        """
        return await self._call_llm(prompt, temperature=0.2)
    
    async def _generate_ai_adapter(self, framework: Dict) -> str:
        prompt = """
        Gere um adaptador para integrar IA generativa no fluxo de desenvolvimento:
        
        Funcionalidades:
        1. Cliente para LM Studio (formato OpenAI)
        2. Rate limiting e retry logic
        3. Cache de respostas
        4. Logging estruturado
        5. Prompt templates para diferentes tarefas (code gen, testes, docs)
        6. Validação de código gerado
        
        Use asyncio para chamadas concorrentes.
        """
        return await self._call_llm(prompt, temperature=0.3)
    
    async def _generate_dashboard(self) -> str:
        prompt = """
        Gere um dashboard interativo usando Streamlit para visualizar:
        
        1. Métricas DORA (antes/depois)
        2. Gráficos de produtividade
        3. Comparação de qualidade de código
        4. Percepção dos desenvolvedores
        5. Análise de riscos
        
        O dashboard deve ler dados de CSV gerados pelo simulador.
        """
        return await self._call_llm(prompt, temperature=0.3)
    
    async def _generate_tests(self) -> str:
        prompt = """
        Gere testes unitários e de integração para o case:
        
        - Testes para o simulador
        - Testes para calculadora de métricas
        - Mock das chamadas LLM
        - Testes de performance
        - Fixtures para dados de exemplo
        
        Use pytest com marcadores e fixtures.
        """
        return await self._call_llm(prompt, temperature=0.2)
    
    async def _generate_docker_config(self) -> str:
        prompt = """
        Gere docker-compose.yml para executar todo o case:
        
        Serviços:
        1. LM Studio (ou API mock para desenvolvimento)
        2. Simulador
        3. Dashboard Streamlit
        4. PostgreSQL para persistência (opcional)
        
        Inclua volumes para dados persistentes.
        """
        return await self._call_llm(prompt, temperature=0.2)
    
    async def _generate_requirements(self) -> str:
        prompt = """
        Gere requirements.txt com todas as dependências necessárias:
        
        Inclua:
        - aiohttp, asyncio
        - pandas, numpy
        - matplotlib, seaborn
        - streamlit
        - pytest
        - pydantic, python-dotenv
        - chromadb (para vector store)
        """
        return await self._call_llm(prompt, temperature=0.1)