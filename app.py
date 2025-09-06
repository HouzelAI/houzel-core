from typing import Any, Dict, Optional
from .domain.types import CompileInput, CompileOutput
from .domain.ports import (
    ContextDetector, PromptOptimizer, SystemMessageBuilder,
    ParameterTuner, SuggestionEngine, HistoryRepository,
    LexicalAnalyzer, SemanticAnalyzer,
)

class RedacaoApp:
    def __init__(
        self,
        ctx: ContextDetector,
        opt: PromptOptimizer,
        sysmsg: SystemMessageBuilder,
        tuner: ParameterTuner,
        sugg: SuggestionEngine,
        history: HistoryRepository,
        lex: Optional[LexicalAnalyzer] = None,
        sem: Optional[SemanticAnalyzer] = None,
    ):
        self.ctx = ctx
        self.opt = opt
        self.sysmsg = sysmsg
        self.tuner = tuner
        self.sugg = sugg
        self.history = history
        self.lex = lex
        self.sem = sem

    def compile(self, inp: CompileInput) -> CompileOutput:
        context = self.ctx.detect(inp.user_input)
        prompt = self.opt.optimize(inp.user_input, context, inp.redacao_texto)
        system = self.sysmsg.build(context)
        params = self.tuner.params_for(context)
        confidence = self._calc_confidence(context)

        out = CompileOutput(
            prompt=prompt,
            system=system,
            temperature=params['temperature'],
            max_tokens=params['max_tokens'],
            context=context,
            confidence=confidence,
            has_image=bool(inp.image_data),
            suggestions=self.sugg.suggest(context, confidence),
        )

        if inp.redacao_texto and self.lex and self.sem:
            analise_lex = self.lex.analyze(inp.redacao_texto)
            analise_sem = self.sem.analyze(inp.redacao_texto, context)
            out.analise_lexica = analise_lex
            out.analise_semantica = analise_sem
            out.resumo_avaliacao = self._resumo(analise_lex, analise_sem, context)

        self.history.save({
            'input': inp.user_input,
            'context': out.context,
            'confidence': out.confidence,
            'temperature_used': out.temperature,
        })
        return out

    # ---------- helpers ----------
    def _calc_confidence(self, context: Dict[str, Any]) -> float:
        """Equivalente ao _calculate_confidence antigo."""
        vals = []
        for key, value in context.items():
            # cada item é uma tupla (label, conf)
            if isinstance(value, tuple) and len(value) == 2 and isinstance(value[1], float):
                vals.append(value[1])
        return (sum(vals) / len(vals)) if vals else 0.5

    def _resumo(self, lex: Dict[str, Any], sem: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        flesch = lex['indices']['flesch_br_aprox']
        nivel_fluidez = 'fácil' if flesch >= 75 else ('mediana' if flesch >= 50 else 'difícil')
        conectivos_totais = sum(lex['conectivos'].values())
        sinais = sem['sinais_discursivos']
        recs = []
        if lex['indices']['ttr_vocabulario'] < 0.4:
            recs.append('Variar o vocabulário para aumentar TTR.')
        if conectivos_totais < max(3, lex['contagem']['sentencas'] // 3):
            recs.append('Inserir mais conectivos para coesão.')
        if not sinais.get('tese'):
            recs.append('Explicitar a tese no 1º parágrafo.')
        tipo, _ = context.get('tipo', ('dissertativa', 0.0))
        if tipo == 'dissertativa' and not sinais.get('proposta_intervencao'):
            recs.append('Adicionar proposta de intervenção clara na conclusão (ENEM).')
        return {
            'fluidez_aproximada': nivel_fluidez,
            'conectivos_encontrados': conectivos_totais,
            'sinais_discursivos': sinais,
            'pontos_rapidos': recs[:4],
        }
