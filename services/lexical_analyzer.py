from typing import Dict, Any, List
import re
from ..domain.ports import LexicalAnalyzer
from ..infra.stopwords_pt import STOPWORDS_PT, CONECTIVOS, LEXICO_ACADEMICO

class SimpleLexicalAnalyzer(LexicalAnalyzer):
    """Analisador léxico leve, sem dependências externas."""

    # ==== Helpers internos ====================================================
    def _tokenize_sentences(self, text: str) -> List[str]:
        s = re.split(r'[.!?]+[\s\n]+', text.strip())
        return [x for x in s if x]

    def _tokenize_words(self, text: str) -> List[str]:
        return re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ'-]+", text.lower())

    def _count_syllables_pt(self, word: str) -> int:
        groups = re.findall(r'[aeiouáéíóúâêôãõü]+', word.lower())
        return max(1, len(groups))

    def _flesch_br(self, words: int, sentences: int, syllables: int) -> float:
        # Flesch-Szigriszt (aprox. para PT)
        if words == 0 or sentences == 0:
            return 0.0
        return 248.835 - 1.015*(words/sentences) - 84.6*(syllables/max(1, words))

    # ==== API principal =======================================================
    def analyze(self, text: str) -> Dict[str, Any]:
        sentences = self._tokenize_sentences(text)
        words = self._tokenize_words(text)
        unique_words = set(words)
        syllables = sum(self._count_syllables_pt(w) for w in words)

        stop_count = sum(1 for w in words if w in STOPWORDS_PT)
        academic_count = sum(1 for w in words if w in LEXICO_ACADEMICO)

        # Conectivos por categoria
        conectivos_counts: Dict[str, int] = {}
        t_lower = text.lower()
        for cat, items in CONECTIVOS.items():
            conectivos_counts[cat] = sum(1 for c in items if c in t_lower)

        ttr = (len(unique_words) / max(1, len(words))) if words else 0.0
        avg_words_per_sentence = (len(words) / max(1, len(sentences))) if sentences else 0.0
        flesch = self._flesch_br(len(words), len(sentences), syllables)

        return {
            'contagem': {
                'sentencas': len(sentences),
                'palavras': len(words),
                'palavras_unicas': len(unique_words),
                'silabas_est': syllables
            },
            'indices': {
                'ttr_vocabulario': round(ttr, 4),
                'media_palavras_por_sentenca': round(avg_words_per_sentence, 2),
                'flesch_br_aprox': round(flesch, 2)
            },
            'stopwords': {
                'quantidade': stop_count,
                'proporcao': round(stop_count / max(1, len(words)), 3) if words else 0.0
            },
            'vocabulario_academico': {
                'quantidade': academic_count,
                'itens_exemplos': sorted(list(LEXICO_ACADEMICO.intersection(unique_words)))[:10]
            },
            'conectivos': conectivos_counts
        }
