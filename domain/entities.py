# redacao_compiler/domain/entities.py
from typing import Dict, Any, Optional, Tuple
from .ports import (
    ContextDetector, PromptOptimizer, SystemMessageBuilder,
    ParameterTuner, SuggestionEngine
)

class SimpleContextDetector(ContextDetector):
    def __init__(self, tipos_redacao, niveis_ensino, acoes_usuario, temas_enem):
        self.tipos_redacao = tipos_redacao
        self.niveis_ensino = niveis_ensino
        self.acoes_usuario = acoes_usuario
        self.temas_enem = temas_enem

    def detect(self, text: str) -> Dict[str, Tuple[Optional[str], float]]:
        text_lower = text.lower()
        return {
            'tipo' : self._detect_tipo_redacao(text_lower),
            'nivel': self._detect_nivel_ensino(text_lower),
            'acao' : self._detect_acao_usuario(text_lower),
            'tema' : self._detect_tema(text_lower),
        }

    # --- helpers privados ---
    def _detect_tipo_redacao(self, text: str) -> Tuple[str, float]:
        scores: Dict[str, float] = {}
        for tipo, config in self.tipos_redacao.items():
            score = 0.0
            for keyword in config['keywords']:
                if keyword in text:
                    score += config['weight']
            if score > 0:
                scores[tipo] = score / len(config['keywords'])
        if scores:
            best_type = max(scores, key=scores.get)
            confidence = min(scores[best_type], 1.0)
            return best_type, confidence
        return 'dissertativa', 0.3

    def _detect_nivel_ensino(self, text: str) -> Tuple[str, float]:
        for nivel, keywords in self.niveis_ensino.items():
            for keyword in keywords:
                if keyword in text:
                    return nivel, 0.8
        return 'medio', 0.5

    def _detect_acao_usuario(self, text: str) -> Tuple[str, float]:
        matches = []
        for acao, config in self.acoes_usuario.items():
            for keyword in config['keywords']:
                if keyword in text:
                    matches.append((acao, config['priority']))
        if matches:
            matches.sort(key=lambda x: x[1])  # menor prioridade = mais alta
            return matches[0][0], 0.9
        return 'exemplo', 0.4

    def _detect_tema(self, text: str) -> Tuple[Optional[str], float]:
        for tema, keywords in self.temas_enem.items():
            for keyword in keywords:
                if keyword in text:
                    return tema, 0.7
        return None, 0.0


class SimplePromptOptimizer(PromptOptimizer):
    def optimize(self, original: str, context: Dict[str, Any], redacao: Optional[str]) -> str:
        _, _ = context.get('tipo', ('dissertativa', 0.0))
        acao, _ = context.get('acao', ('exemplo', 0.0))

        if acao in ['correcao', 'feedback'] and redacao:
            if acao == 'correcao':
                return f"""{original}

REDAÇÃO PARA CORRIGIR:
{redacao}

Por favor, identifique erros e sugira melhorias específicas.
"""
            else:  # feedback
                return f"""{original}

REDAÇÃO PARA AVALIAR:
{redacao}

Por favor, dê feedback detalhado seguindo critérios oficiais de correção.
"""
        return original


class SimpleSystemMessageBuilder(SystemMessageBuilder):
    """
    Usa mapas injetados:
      - i_tipo:  dict[str, list[str]]
      - i_nivel: dict[str, list[str]]
      - i_acao:  dict[str, list[str]]
      - i_tema:  dict[str, str]   (uma string por tema)
    """
    def __init__(self, instr_por_tipo, instr_por_nivel, instr_por_acao, instr_por_tema):
        self.i_tipo  = instr_por_tipo
        self.i_nivel = instr_por_nivel
        self.i_acao  = instr_por_acao
        self.i_tema  = instr_por_tema

    def build(self, context: Dict[str, Any]) -> str:
        tipo, _  = context.get('tipo', ('dissertativa', 0.0))
        nivel, _ = context.get('nivel', ('medio', 0.0))
        acao, _  = context.get('acao', ('exemplo', 0.0))
        tema, _  = context.get('tema', (None, 0.0))

        instructions: list[str] = []
        instructions.extend(self.i_tipo.get(tipo, []))
        instructions.extend(self.i_nivel.get(nivel, []))
        instructions.extend(self.i_acao.get(acao, []))

        if tema and tema in self.i_tema:
            instructions.append(self.i_tema[tema])

        return ('. '.join(instructions) + '.').replace('..', '.')


class SimpleParameterTuner(ParameterTuner):
    def params_for(self, context: Dict[str, Any]) -> Dict[str, Any]:
        tipo, _ = context.get('tipo', ('dissertativa', 0.0))
        acao, _ = context.get('acao', ('exemplo', 0.0))

        temperature_map = {
            'correcao': 0.2,
            'feedback': 0.25,
            'estrutura': 0.3,
            'argumentos': 0.4,
            'exemplo': 0.5,
        }
        base_temperature = 0.7 if tipo == 'narrativa' else temperature_map.get(acao, 0.5)

        max_tokens_map = {
            'correcao': 1500,
            'feedback': 1200,
            'estrutura': 1000,
            'argumentos': 1200,
            'exemplo': 2000,
        }
        return {
            'temperature': base_temperature,
            'max_tokens': max_tokens_map.get(acao, 1500),
        }


class SimpleSuggestionEngine(SuggestionEngine):
    def suggest(self, context: Dict[str, Any], confidence: float) -> list[str]:
        suggestions: list[str] = []
        tipo, tipo_conf   = context.get('tipo', ('dissertativa', 0.0))
        acao, acao_conf   = context.get('acao', ('exemplo', 0.0))
        tema, tema_conf   = context.get('tema', (None, 0.0))

        if tipo_conf < 0.6:
            suggestions.append("Considere especificar melhor o tipo de redação (dissertativa, narrativa, etc.)")
        if tema_conf == 0 and acao == 'exemplo':
            suggestions.append("Para um exemplo melhor, especifique o tema da redação")
        if acao == 'correcao' and acao_conf < 0.8:
            suggestions.append("Para correção, anexe o texto da redação")
        if confidence < 0.5:
            suggestions.append("Tente ser mais específico sobre o que precisa")

        return suggestions
