# Reexporta tipos e portas (interfaces) — API pública do domínio
from .types import CompileInput, CompileOutput
from .ports import (
    ContextDetector, PromptOptimizer, SystemMessageBuilder,
    ParameterTuner, SuggestionEngine, HistoryRepository,
    LexicalAnalyzer, SemanticAnalyzer,
)

# Implementações default “simples” (se você quiser expor)
from .entities import (
    SimpleContextDetector, SimplePromptOptimizer, SimpleSystemMessageBuilder,
    SimpleParameterTuner, SimpleSuggestionEngine,
)

__all__ = [
    # Tipos
    "CompileInput", "CompileOutput",
    # Portas
    "ContextDetector", "PromptOptimizer", "SystemMessageBuilder",
    "ParameterTuner", "SuggestionEngine", "HistoryRepository",
    "LexicalAnalyzer", "SemanticAnalyzer",
    # Implementações simples
    "SimpleContextDetector", "SimplePromptOptimizer", "SimpleSystemMessageBuilder",
    "SimpleParameterTuner", "SimpleSuggestionEngine",
]
