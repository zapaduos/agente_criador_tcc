from typing import Dict, Any, List
from .base_agent import BaseAgent, ModelType, AgentContext
from .literature_reviewer import LiteratureReviewer
from .framework_architect import FrameworkArchitect
from .academic_writer import AcademicWriter
from .code_generator import CodeGenerator
from .metrics_analyzer import MetricsAnalyzer
from .risk_assessor import RiskAssessor
from .slide_designer import SlideDesigner
from .data_simulator import DataSimulator

class Orchestrator(BaseAgent):
    """Agente orquestrador - coordenador principal"""
    
    def __init__(self, llm_client):
        super().__init__(llm_client, ModelType.LLAMA_3_1_8B, "Orchestrator")
        self.agents = {}
        self.current_phase = 0
        self.phases = [
            "literature_review",
            "framework_definition",
            "risk_assessment", 
            "data_simulation",
            "metrics_definition",
            "tcc_writing",
            "case_generation",
            "ppt_creation"
        ]
    
    def get_system_prompt(self) -> str:
        return """Você é um coordenador de projeto de TCC especializado em Engenharia de Software.
        Sua função é orquestrar múltiplos agentes para construir um TCC completo sobre
        Framework para Integração de IA Generativa no Desenvolvimento Ágil.
        
        Você deve:
        1. Planejar a ordem de execução dos agentes
        2. Garantir que cada agente receba o contexto correto
        3. Validar outputs e decidir se precisa de refinamento
        4. Manter a coerência geral do trabalho
        """
    
    async def execute(self, input_data: Dict[str, Any], context: AgentContext) -> Dict[str, Any]:
        """Executa o fluxo completo de criação do TCC"""
        
        # Inicializa agentes
        self._init_agents()
        
        results = {}
        context = AgentContext(previous_outputs={}, tcc_structure=input_data.get("structure", {}))
        
        for phase in self.phases:
            print(f"\n📌 Executando fase: {phase}")
            
            if phase == "literature_review":
                results[phase] = await self.agents["literature_reviewer"].execute(
                    {"topic": "IA Generativa em Engenharia de Software"},
                    context
                )
                
            elif phase == "framework_definition":
                results[phase] = await self.agents["framework_architect"].execute(
                    {"literature": results.get("literature_review", {})},
                    context
                )
                
            elif phase == "risk_assessment":
                results[phase] = await self.agents["risk_assessor"].execute(
                    {"framework": results.get("framework_definition", {})},
                    context
                )
                
            elif phase == "data_simulation":
                results[phase] = await self.agents["data_simulator"].execute(
                    {"scenario": "agile_team_with_ai", "n_teams": 3},
                    context
                )
                
            elif phase == "metrics_definition":
                results[phase] = await self.agents["metrics_analyzer"].execute(
                    {"data": results.get("data_simulation", {})},
                    context
                )
                
            elif phase == "tcc_writing":
                results[phase] = await self.agents["academic_writer"].execute(
                    {
                        "literature": results.get("literature_review"),
                        "framework": results.get("framework_definition"),
                        "risks": results.get("risk_assessment"),
                        "metrics": results.get("metrics_definition")
                    },
                    context
                )
                
            elif phase == "case_generation":
                results[phase] = await self.agents["code_generator"].execute(
                    {
                        "framework": results.get("framework_definition"),
                        "metrics": results.get("metrics_definition")
                    },
                    context
                )
                
            elif phase == "ppt_creation":
                results[phase] = await self.agents["slide_designer"].execute(
                    {"tcc_content": results.get("tcc_writing", {})},
                    context
                )
            
            # Atualiza contexto com outputs
            context.previous_outputs.update(results)
            
        return results
    
    def _init_agents(self):
        """Inicializa todos os agentes"""
        self.agents = {
            "literature_reviewer": LiteratureReviewer(self.llm_client),
            "framework_architect": FrameworkArchitect(self.llm_client),
            "risk_assessor": RiskAssessor(self.llm_client),
            "data_simulator": DataSimulator(self.llm_client),
            "metrics_analyzer": MetricsAnalyzer(self.llm_client),
            "academic_writer": AcademicWriter(self.llm_client),
            "code_generator": CodeGenerator(self.llm_client),
            "slide_designer": SlideDesigner(self.llm_client)
        }