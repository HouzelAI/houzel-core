from dataclasses import dataclass
from typing import Any, Dict, Optional

@dataclass
class CompileInput:
    user_input: str
    redacao_texto: Optional[str] = None
    image_data: Optional[str] = None

@dataclass
class CompileOutput:
    prompt: str
    system: str
    temperature: float
    max_tokens: int
    context: Dict[str, Any]
    confidence: float
    has_image: bool
    suggestions: list[str]
    analise_lexica: Optional[Dict[str, Any]] = None
    analise_semantica: Optional[Dict[str, Any]] = None
    resumo_avaliacao: Optional[Dict[str, Any]] = None
