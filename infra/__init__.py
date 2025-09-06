# Repositórios e recursos utilitários disponíveis para quem quiser compor manualmente
from .history_repo_mem import InMemoryHistoryRepository

# Recursos estáticos (opcional expor)
from .stopwords_pt import (
    STOPWORDS_PT, CONECTIVOS, LEXICO_ACADEMICO,
    MARC_TES, MARC_REFUT, MARC_CONC, MARC_INTERV,
)

__all__ = [
    "InMemoryHistoryRepository",
    "STOPWORDS_PT", "CONECTIVOS", "LEXICO_ACADEMICO",
    "MARC_TES", "MARC_REFUT", "MARC_CONC", "MARC_INTERV",
]
