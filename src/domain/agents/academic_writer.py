from typing import Dict, Any
from .base_agent import BaseAgent, ModelType, AgentContext

class AcademicWriter(BaseAgent):
    """Agente responsável por escrever o TCC no formato acadêmico"""
    
    def __init__(self, llm_client):
        super().__init__(llm_client, ModelType.QWEN_25_CODER, "AcademicWriter")
    
    def get_system_prompt(self) -> str:
        return """Você é um pesquisador e escritor acadêmico especializado em Engenharia de Software.
        Você escreve no formato ABNT, com linguagem formal e técnica.
        
        Regras:
        - Use português formal culto
        - Siga estrutura de TCC: Introdução, Referencial Teórico, Metodologia, Resultados, Conclusão
        - Inclua citações no formato (Autor, ano)
        - Seja específico e evite generalizações
        - Mantenha coerência com o framework proposto
        """
    
    async def execute(self, input_data: Dict[str, Any], context: AgentContext) -> Dict[str, Any]:
        """Escreve as seções do TCC"""
        
        tcc_sections = {}
        
        # Seção 1: Introdução (baseada no projeto)
        if "introduction" not in tcc_sections:
            tcc_sections["introduction"] = await self._write_introduction(input_data)
        
        # Seção 2: Referencial Teórico (baseado na literatura)
        if "literature" in input_data:
            tcc_sections["theoretical_framework"] = await self._write_theoretical_framework(
                input_data["literature"]
            )
        
        # Seção 3: Framework Proposto
        if "framework" in input_data:
            tcc_sections["proposed_framework"] = await self._write_framework_section(
                input_data["framework"]
            )
        
        # Seção 4: Metodologia
        tcc_sections["methodology"] = await self._write_methodology()
        
        # Seção 5: Resultados e Métricas
        if "metrics" in input_data:
            tcc_sections["results"] = await self._write_results(input_data["metrics"])
        
        # Seção 6: Riscos e Governança
        if "risks" in input_data:
            tcc_sections["governance"] = await self._write_governance(input_data["risks"])
        
        # Seção 7: Conclusão
        tcc_sections["conclusion"] = await self._write_conclusion(tcc_sections)
        
        return tcc_sections
    
    async def _write_introduction(self, data: Dict) -> str:
        prompt = f"""
        Escreva a seção de INTRODUÇÃO do TCC baseado no seguinte resumo do projeto:
        
        Problema: {data.get('problem_statement', 'Integração de IA generativa no desenvolvimento ágil')}
        Objetivo Geral: {data.get('general_objective', 'Propor framework para integração de IA')}
        
        A introdução deve conter:
        1. Contextualização do tema
        2. Problema de pesquisa
        3. Justificativa
        4. Objetivos (geral e específicos)
        5. Estrutura do trabalho
        
        Escreva em estilo acadêmico formal, com aproximadamente 1500 palavras.
        """
        return await self._call_llm(prompt, temperature=0.5)
    
    async def _write_theoretical_framework(self, literature: Dict) -> str:
        # Implementação baseada nos papers revisados
        pass
    
    async def _write_methodology(self) -> str:
        prompt = """
        Escreva a seção de METODOLOGIA do TCC baseada no projeto do aluno.
        
        Inclua:
        1. Classificação da pesquisa (aplicada, exploratória, abordagem mista)
        2. Unidade de análise
        3. Etapas da pesquisa (7 etapas conforme projeto)
        4. Técnicas de coleta (análise documental, observação, entrevistas, questionários, métricas)
        5. Métricas de avaliação (DORA, qualidade, produtividade)
        6. Critérios de sucesso
        7. Técnicas de análise (qualitativa e quantitativa)
        8. Considerações éticas
        9. Ameaças à validade
        
        Escreva em estilo acadêmico, com aproximadamente 1200 palavras.
        """
        return await self._call_llm(prompt, temperature=0.4)
    
    async def _write_results(self, metrics: Dict) -> str:
        # Escreve resultados baseado nas métricas simuladas/analisadas
        pass
    
    async def _write_governance(self, risks: Dict) -> str:
        # Escreve seção de governança e mitigação de riscos
        pass
    
    async def _write_conclusion(self, all_sections: Dict) -> str:
        # Escreve conclusão e trabalhos futuros
        pass