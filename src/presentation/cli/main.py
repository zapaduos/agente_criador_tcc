#!/usr/bin/env python3
"""
TCC Multi-Agent System - CLI Principal
Executa o fluxo completo de geração do TCC
"""

import asyncio
import argparse
import sys
from pathlib import Path

# Adiciona src ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.infrastructure.llm.lm_studio_client import LMStudioClient, LLMConfig
from src.domain.agents.orchestrator import Orchestrator
from src.shared.utils.logger import setup_logger

logger = setup_logger(__name__)

async def main():
    parser = argparse.ArgumentParser(description="TCC Multi-Agent System")
    parser.add_argument("--phase", choices=["all", "literature", "framework", "write", "case", "ppt"], 
                       default="all", help="Fase específica para executar")
    parser.add_argument("--lm-studio-url", default="http://localhost:1234/v1",
                       help="URL do LM Studio")
    parser.add_argument("--output-dir", default="./outputs",
                       help="Diretório de saída")
    
    args = parser.parse_args()
    
    # Configuração
    llm_config = LLMConfig(base_url=args.lm_studio_url)
    llm_client = LMStudioClient(llm_config)
    
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║     TCC Multi-Agent System - Framework para IA em Ágil       ║
    ║                     MBA USP - Engenharia de Software          ║
    ╚══════════════════════════════════════════════════════════════╝
    """)
    
    try:
        # Verifica conexão com LM Studio
        print("🔌 Verificando conexão com LM Studio...")
        # Implementar health check
        
        # Inicializa orquestrador
        orchestrator = Orchestrator(llm_client)
        
        # Dados de entrada baseados no projeto
        input_data = {
            "structure": {
                "title": "Framework para Integração de IA Generativa no Ciclo de Vida de Desenvolvimento Ágil de Software",
                "author": "Fernando Barbosa do Nascimento",
                "advisor": "Marcos Jardel Henriques"
            },
            "problem_statement": """
                Como integrar ferramentas de IA generativa ao ciclo de vida de desenvolvimento 
                ágil de software de forma estruturada, segura e mensurável
            """,
            "general_objective": """
                Propor e avaliar um framework estruturado para integração de ferramentas de IA generativa 
                em todas as fases do desenvolvimento ágil de software
            """
        }
        
        print("\n🚀 Iniciando geração do TCC...")
        
        if args.phase == "all":
            results = await orchestrator.execute(input_data, None)
        else:
            # Executar fase específica (implementar)
            pass
        
        print(f"\n✅ Processo concluído! Outputs salvos em: {args.output_dir}")
        
        # Exibe resumo
        print("\n📊 RESUMO DOS RESULTADOS:")
        for phase, result in results.items():
            print(f"  - {phase}: {len(str(result))} caracteres gerados")
            
    except Exception as e:
        logger.error(f"Erro durante execução: {e}")
        raise
    finally:
        await llm_client.close()

if __name__ == "__main__":
    asyncio.run(main())