from typing import Dict, Any, Optional, List
import re
from ..domain.ports import SemanticAnalyzer
from ..infra.stopwords_pt import (
    CONECTIVOS, MARC_TES, MARC_REFUT, MARC_CONC, MARC_INTERV,
    STOPWORDS_PT, SENT_POS, SENT_NEG
)

class SimpleSemanticAnalyzer(SemanticAnalyzer):
    """Analisador semântico leve; aceita vocabulário de temas via __init__."""
    def __init__(self, temas_vocab: Optional[Dict[str, List[str]]] = None):
        # Ex.: {'meio_ambiente': ['meio ambiente','sustentabilidade', ...], ...}
        self.temas_vocab = temas_vocab or {}

    # ==== Helpers =============================================================
    def _tokenize_words(self, text: str):
        return re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ'-]+", text.lower())

    # ==== API principal =======================================================
    def analyze(self, text: str, context: Dict[str, Any]) -> Dict[str, Any]:
        t = text.lower()

        tese = any(m in t for m in MARC_TES)
        refut = any(m in t for m in MARC_REFUT)
        conclusao = any(m in t for m in MARC_CONC)
        intervencao = any(m in t for m in MARC_INTERV)

        # Coesão (soma de conectivos encontrados)
        coesao = sum(
            sum(1 for c in items if c in t)
            for _, items in CONECTIVOS.items()
        )

        # “Named entities” heurísticas: tokens Capitalizados no meio do texto
        candidatos_ne = re.findall(r'\b[A-ZÁÉÍÓÚÂÊÔÃÕÄËÏÖÜ][a-záéíóúâêôãõäëïöü]+\b', text)
        entidades = [ne for ne in candidatos_ne if ne.lower() not in STOPWORDS_PT][:15]

        # Sentimento raso por léxico
        words = self._tokenize_words(text)
        score_sent = sum(1 for w in words if w in SENT_POS) - sum(1 for w in words if w in SENT_NEG)
        sentimento = 'positivo' if score_sent > 0 else ('negativo' if score_sent < 0 else 'neutro')

        # Aderência ao tema detectado (se houver)
        tema, _ = context.get('tema', (None, 0.0))
        tema_overlap = 0
        if tema and tema in self.temas_vocab:
            tema_overlap = sum(1 for kw in self.temas_vocab[tema] if kw in t)

        # Marcadores por parágrafo (duplas que separam blocos)
        paragrafos = [p.strip() for p in re.split(r'\n{2,}', text.strip()) if p.strip()]
        estrutura = []
        for i, p in enumerate(paragrafos, 1):
            pl = p.lower()
            estrutura.append({
                'paragrafo': i,
                'tem_tese': any(m in pl for m in MARC_TES),
                'tem_contraste_ou_refutacao': any(m in pl for m in MARC_REFUT) or any(c in pl for c in CONECTIVOS['contraste']),
                'tem_conclusao': any(m in pl for m in MARC_CONC) or any(c in pl for c in CONECTIVOS['conclusao']),
                'tem_intervencao': any(m in pl for m in MARC_INTERV)
            })

        return {
            'sinais_discursivos': {
                'tese': tese,
                'refutacao': refut,
                'conclusao': conclusao,
                'proposta_intervencao': intervencao
            },
            'coesao_conectivos_total': coesao,
            'sentimento_lexical': sentimento,
            'entidades_nomeadas_heuristicas': entidades,
            'aderencia_tema_detectado': {
                'tema': tema,
                'ocorrencias_de_palavras_relacionadas': tema_overlap
            },
            'estrutura_por_paragrafo': estrutura
        }
