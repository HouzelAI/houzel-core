from typing import Optional

from .app import RedacaoApp
from .domain.entities import (
    SimpleContextDetector,
    SimplePromptOptimizer,
    SimpleSystemMessageBuilder,
    SimpleParameterTuner,
    SimpleSuggestionEngine,
)
from .infra.history_repo_mem import InMemoryHistoryRepository
from .services.lexical_analyzer import SimpleLexicalAnalyzer
from .services.semantic_analyzer import SimpleSemanticAnalyzer

from .settings import (
    MAPAS_TIPOS,
    MAPAS_NIVEIS,
    MAPAS_ACOES,
    MAPAS_TEMAS,
    INSTR_TIPO,
    INSTR_NIVEL,
    INSTR_ACAO,
    INSTR_TEMA,
)

__all__ = ["build_app"]

def build_app(
    *,
    ctx: Optional[SimpleContextDetector] = None,
    opt: Optional[SimplePromptOptimizer] = None,
    sysmsg: Optional[SimpleSystemMessageBuilder] = None,
    tuner: Optional[SimpleParameterTuner] = None,
    sugg: Optional[SimpleSuggestionEngine] = None,
    history: Optional[InMemoryHistoryRepository] = None,
    lex: Optional[SimpleLexicalAnalyzer] = None,
    sem: Optional[SimpleSemanticAnalyzer] = None,
) -> RedacaoApp:
    """
    Monta a aplicação com as implementações padrão.
    Todas as dependências podem ser sobrescritas via kwargs.
    """

    # Domain services
    ctx = ctx or SimpleContextDetector(
        tipos_redacao=MAPAS_TIPOS,
        niveis_ensino=MAPAS_NIVEIS,
        acoes_usuario=MAPAS_ACOES,
        temas_enem=MAPAS_TEMAS,
    )
    opt = opt or SimplePromptOptimizer()
    sysmsg = sysmsg or SimpleSystemMessageBuilder(
        instr_por_tipo=INSTR_TIPO,
        instr_por_nivel=INSTR_NIVEL,
        instr_por_acao=INSTR_ACAO,
        instr_por_tema=INSTR_TEMA,
    )
    tuner = tuner or SimpleParameterTuner()
    sugg = sugg or SimpleSuggestionEngine()

    # Infra
    history = history or InMemoryHistoryRepository()

    # Analyzers
    lex = lex or SimpleLexicalAnalyzer()
    sem = sem or SimpleSemanticAnalyzer(temas_vocab=MAPAS_TEMAS)

    return RedacaoApp(ctx, opt, sysmsg, tuner, sugg, history, lex, sem)
