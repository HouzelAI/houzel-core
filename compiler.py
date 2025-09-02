
from typing import Dict, Any, Optional, Tuple
from datetime import datetime


class RedacaoCompiler:
    """
    Compilador principal que analisa input do usuário e otimiza
    para obter melhores respostas do ChatGPT no contexto de redações
    """

    def __init__(self):
        """Inicializa compilador com configurações padrão"""

        # =============================================================
        # CONFIGURAÇÃO DE DETECÇÃO - Padrões de palavras-chave
        # =============================================================

        self.tipos_redacao = {
            'dissertativa': {
                'keywords': ['dissertativa', 'argumentativa', 'enem', 'vestibular',
                             'opinião', 'defenda', 'argumente', 'tese', 'posicione'],
                'weight': 1.0
            },
            'narrativa': {
                'keywords': ['narrativa', 'história', 'conto', 'conte', 'narre',
                             'personagem', 'enredo', 'era uma vez', 'relato'],
                'weight': 1.0
            },
            'descritiva': {
                'keywords': ['descritiva', 'descreva', 'descrição', 'retrate',
                             'caracterize', 'apresente'],
                'weight': 1.0
            },
            'carta': {
                'keywords': ['carta', 'email', 'correspondência', 'destinatário',
                             'remetente', 'formal', 'informal'],
                'weight': 1.0
            },
            'artigo': {
                'keywords': ['artigo', 'jornal', 'revista', 'blog', 'editorial',
                             'publicar', 'matéria'],
                'weight': 1.0
            }
        }

        self.niveis_ensino = {
            'fundamental': ['fundamental', '6º', '7º', '8º', '9º', 'sexto',
                            'sétimo', 'oitavo', 'nono', 'anos iniciais', 'anos finais'],
            'medio': ['médio', 'ensino médio', '1º', '2º', '3º', 'primeiro',
                      'segundo', 'terceiro', 'enem', 'vestibular', 'pré-vestibular'],
            'superior': ['superior', 'faculdade', 'universidade', 'graduação',
                         'pós-graduação', 'mestrado', 'doutorado', 'acadêmico'],
            'concurso': ['concurso', 'público', 'seleção', 'processo seletivo',
                         'prova', 'certame']
        }

        self.acoes_usuario = {
            'correcao': {
                'keywords': ['corrija', 'corrigir', 'revisão', 'revisar', 'erro',
                             'melhorar', 'correta', 'fix', 'conserte'],
                'priority': 1
            },
            'feedback': {
                'keywords': ['feedback', 'avaliação', 'nota', 'pontuação', 'avalie',
                             'analise', 'critique', 'opinião sobre', 'o que acha'],
                'priority': 2
            },
            'estrutura': {
                'keywords': ['estrutura', 'organizar', 'esquema', 'plano', 'roteiro',
                             'como montar', 'como fazer', 'passo a passo'],
                'priority': 3
            },
            'argumentos': {
                'keywords': ['argumentos', 'tese', 'defesa', 'pontos', 'ideias',
                             'o que falar', 'o que escrever', 'conteúdo'],
                'priority': 4
            },
            'exemplo': {
                'keywords': ['exemplo', 'modelo', 'template', 'base', 'demonstre',
                             'mostre', 'sample', 'amostra'],
                'priority': 5
            }
        }

        self.temas_enem = {
            'meio_ambiente': ['meio ambiente', 'sustentabilidade', 'poluição',
                              'clima', 'ecologia', 'aquecimento global', 'preservação'],
            'educacao': ['educação', 'escola', 'ensino', 'aprendizagem', 'professor',
                         'estudante', 'conhecimento', 'formação'],
            'tecnologia': ['tecnologia', 'internet', 'digital', 'redes sociais',
                           'inteligência artificial', 'inovação', 'computador'],
            'saude': ['saúde', 'medicina', 'doença', 'sus', 'pandemia', 'hospital',
                      'tratamento', 'prevenção'],
            'violencia': ['violência', 'criminalidade', 'segurança', 'crime',
                          'agressão', 'conflito'],
            'desigualdade': ['desigualdade', 'pobreza', 'social', 'distribuição de renda',
                             'exclusão', 'diferenças sociais'],
            'democracia': ['democracia', 'política', 'eleição', 'voto', 'cidadania',
                           'participação política'],
            'trabalho': ['trabalho', 'emprego', 'profissão', 'mercado de trabalho',
                         'carreira', 'trabalhador'],
            'preconceito': ['preconceito', 'discriminação', 'racismo', 'machismo',
                            'homofobia', 'intolerância'],
            'cultura': ['cultura', 'arte', 'literatura', 'música', 'tradição',
                        'identidade cultural', 'diversidade']
        }

        # Histórico para análise
        self.compilations_history = []

    def compile(self, user_input: str, redacao_texto: Optional[str] = None,
                image_data: Optional[str] = None) -> Dict[str, Any]:
        """
        Método principal que compila o input do usuário

        Args:
            user_input: Texto digitado pelo usuário
            redacao_texto: Texto da redação (se houver, para correção/feedback)
            image_data: Dados de imagem (se houver)

        Returns:
            Dict com prompt otimizado, system message e configurações
        """

        # 1. DETECTA CONTEXTO
        context = self._detect_context(user_input)

        # 2. OTIMIZA PROMPT
        optimized_prompt = self._optimize_prompt(user_input, context, redacao_texto)

        # 3. GERA SYSTEM MESSAGE
        system_message = self._generate_system_message(context)

        # 4. DEFINE PARÂMETROS
        api_params = self._get_api_parameters(context)

        # 5. CALCULA CONFIANÇA
        confidence = self._calculate_confidence(context)

        # 6. MONTA RESULTADO
        result = {
            'prompt': optimized_prompt,
            'system': system_message,
            'temperature': api_params['temperature'],
            'max_tokens': api_params['max_tokens'],
            'context': context,
            'confidence': confidence,
            'has_image': bool(image_data),
            'suggestions': self._generate_suggestions(context, confidence)
        }

        # 7. SALVA NO HISTÓRICO (para análise posterior)
        self._save_to_history(user_input, result)

        return result

    def _detect_context(self, text: str) -> Dict[str, Any]:
        """
        Detecta o contexto do input do usuário

        Returns:
            Dict com tipo, nível, ação e tema detectados
        """
        text_lower = text.lower()

        return {
            'tipo': self._detect_tipo_redacao(text_lower),
            'nivel': self._detect_nivel_ensino(text_lower),
            'acao': self._detect_acao_usuario(text_lower),
            'tema': self._detect_tema(text_lower)
        }

    def _detect_tipo_redacao(self, text: str) -> Tuple[str, float]:
        """Detecta tipo de redação com score de confiança"""
        scores = {}

        for tipo, config in self.tipos_redacao.items():
            score = 0
            for keyword in config['keywords']:
                if keyword in text:
                    score += config['weight']

            if score > 0:
                scores[tipo] = score / len(config['keywords'])

        if scores:
            best_type = max(scores, key=scores.get)
            confidence = min(scores[best_type], 1.0)
            return best_type, confidence

        # Default para dissertativa (mais comum no contexto acadêmico)
        return 'dissertativa', 0.3

    def _detect_nivel_ensino(self, text: str) -> Tuple[str, float]:
        """Detecta nível de ensino"""
        for nivel, keywords in self.niveis_ensino.items():
            for keyword in keywords:
                if keyword in text:
                    return nivel, 0.8

        # Default para ensino médio (contexto ENEM)
        return 'medio', 0.5

    def _detect_acao_usuario(self, text: str) -> Tuple[str, float]:
        """Detecta ação desejada pelo usuário"""
        matches = []

        for acao, config in self.acoes_usuario.items():
            for keyword in config['keywords']:
                if keyword in text:
                    matches.append((acao, config['priority']))

        if matches:
            # Ordena por prioridade (menor número = maior prioridade)
            matches.sort(key=lambda x: x[1])
            return matches[0][0], 0.9

        # Default para exemplo
        return 'exemplo', 0.4

    def _detect_tema(self, text: str) -> Tuple[Optional[str], float]:
        """Detecta tema específico da redação"""
        for tema, keywords in self.temas_enem.items():
            for keyword in keywords:
                if keyword in text:
                    return tema, 0.7

        return None, 0.0

    def _optimize_prompt(self, original: str, context: Dict[str, Any],
                         redacao_texto: Optional[str] = None) -> str:
        """
        Otimiza o prompt baseado no contexto detectado
        """
        tipo, _ = context['tipo']
        acao, _ = context['acao']

        # Para correção e feedback, inclui o texto da redação
        if acao in ['correcao', 'feedback'] and redacao_texto:
            if acao == 'correcao':
                return f"""
{original}

REDAÇÃO PARA CORRIGIR:
{redacao_texto}

Por favor, identifique erros e sugira melhorias específicas.
"""
            elif acao == 'feedback':
                return f"""
{original}

REDAÇÃO PARA AVALIAR:
{redacao_texto}

Por favor, dê feedback detalhado seguindo critérios oficiais de correção.
"""

        # Para outros casos, retorna o prompt original
        return original

    def _generate_system_message(self, context: Dict[str, Any]) -> str:
        """
        Gera mensagem do sistema baseada no contexto
        """
        tipo, _ = context['tipo']
        nivel, _ = context['nivel']
        acao, _ = context['acao']
        tema, _ = context['tema']

        instructions = []

        # Instruções base por tipo de redação
        tipo_instructions = {
            'dissertativa': [
                "Foque na estrutura dissertativo-argumentativa: introdução com tese, desenvolvimento com argumentos e conclusão",
                "Use a norma culta da língua portuguesa",
                "Desenvolva argumentos consistentes e bem fundamentados com dados e exemplos"
            ],
            'narrativa': [
                "Desenvolva uma narrativa completa com enredo, personagens, tempo e espaço bem definidos",
                "Use elementos narrativos como narrador, discurso direto/indireto e figuras de linguagem"
            ],
            'descritiva': [
                "Crie descrições detalhadas e sensoriais do objeto/pessoa/lugar",
                "Use adjetivos variados e figuras de linguagem apropriadas"
            ],
            'carta': [
                "Siga a estrutura formal de carta: cabeçalho, vocativo, corpo, despedida e assinatura",
                "Adeque a linguagem ao destinatário e contexto"
            ],
            'artigo': [
                "Estruture como artigo jornalístico: título atrativo, lead, desenvolvimento e conclusão",
                "Use linguagem clara e objetiva adequada ao público"
            ]
        }

        instructions.extend(tipo_instructions.get(tipo, []))

        # Ajustes por nível de ensino
        nivel_instructions = {
            'fundamental': [
                "Use linguagem adequada ao ensino fundamental, clara e direta",
                "Mantenha estrutura mais simples e didática"
            ],
            'medio': [
                "Siga critérios do ENEM: competências 1-5 (norma culta, compreensão, argumentação, coesão, proposta)",
                "Use repertório sociocultural diversificado e legitimado",
                "Inclua proposta de intervenção detalhada quando necessário"
            ],
            'superior': [
                "Use linguagem acadêmica mais sofisticada e precisa",
                "Inclua referências teóricas e citações quando apropriado",
                "Demonstre pensamento crítico e análise aprofundada"
            ],
            'concurso': [
                "Siga rigorosamente a norma culta e seja objetivo",
                "Foque em clareza, coesão e argumentação sólida"
            ]
        }

        instructions.extend(nivel_instructions.get(nivel, []))

        # Ajustes por ação solicitada
        acao_instructions = {
            'correcao': [
                "Identifique erros gramaticais, ortográficos, de pontuação e estrutura textual",
                "Sugira melhorias específicas e justifique cada correção",
                "Mantenha o estilo e intenção originais do autor"
            ],
            'feedback': [
                "Avalie seguindo critérios oficiais de correção (competências do ENEM se aplicável)",
                "Dê nota ou conceito detalhado por aspecto avaliado",
                "Destaque pontos fortes e áreas que precisam melhorar",
                "Seja construtivo e específico nas sugestões"
            ],
            'estrutura': [
                "Crie um esquema detalhado com introdução, desenvolvimento e conclusão",
                "Sugira argumentos principais e secundários organizados logicamente",
                "Indique conectivos e estratégias de coesão"
            ],
            'argumentos': [
                "Liste argumentos sólidos fundamentados em dados, exemplos e autoridades",
                "Organize por ordem de relevância e impacto",
                "Inclua possíveis contra-argumentos e refutações"
            ],
            'exemplo': [
                "Crie um modelo completo seguindo todos os critérios exigidos",
                "Demonstre as melhores práticas na execução",
                "Use como referência para o usuário aprender"
            ]
        }

        instructions.extend(acao_instructions.get(acao, []))

        # Instruções específicas por tema
        if tema:
            tema_instructions = {
                'meio_ambiente': "Utilize dados sobre sustentabilidade, mudanças climáticas e políticas ambientais brasileiras",
                'educacao': "Referencie dados educacionais brasileiros, IDEB, políticas educacionais",
                'tecnologia': "Aborde impactos sociais da tecnologia, transformação digital, inclusão digital",
                'saude': "Considere dados do SUS, políticas de saúde pública, epidemiologia",
                'violencia': "Use estatísticas de segurança pública, causas sociais da violência",
                'desigualdade': "Referencie IBGE, coeficiente de Gini, políticas sociais brasileiras",
                'democracia': "Aborde participação cidadã, instituições democráticas, história política brasileira",
                'trabalho': "Considere mercado de trabalho brasileiro, CLT, transformações no mundo do trabalho",
                'preconceito': "Aborde legislação antidiscriminação, movimentos sociais, dados demográficos",
                'cultura': "Referencie diversidade cultural brasileira, políticas culturais, patrimônio"
            }

            if tema in tema_instructions:
                instructions.append(tema_instructions[tema])

        return '. '.join(instructions) + '.'

    def _get_api_parameters(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Define parâmetros da API baseado no contexto
        """
        tipo, _ = context['tipo']
        acao, _ = context['acao']

        # Temperature baseada na ação (precisão vs criatividade)
        temperature_map = {
            'correcao': 0.2,  # Muito preciso para correções
            'feedback': 0.25,  # Preciso mas pode variar um pouco
            'estrutura': 0.3,  # Estruturado mas flexível
            'argumentos': 0.4,  # Equilibrado
            'exemplo': 0.5  # Ligeiramente mais criativo
        }

        # Ajuste por tipo
        if tipo == 'narrativa':
            base_temperature = 0.7  # Narrativas são mais criativas
        else:
            base_temperature = temperature_map.get(acao, 0.5)

        # Max tokens baseado na ação
        max_tokens_map = {
            'correcao': 1500,
            'feedback': 1200,
            'estrutura': 1000,
            'argumentos': 1200,
            'exemplo': 2000  # Exemplos completos precisam mais espaço
        }

        return {
            'temperature': base_temperature,
            'max_tokens': max_tokens_map.get(acao, 1500)
        }

    def _calculate_confidence(self, context: Dict[str, Any]) -> float:
        """
        Calcula confiança geral da detecção
        """
        confidences = [conf for _, conf in context.values() if isinstance(conf, float)]

        if confidences:
            return sum(confidences) / len(confidences)

        return 0.5  # Confiança média se não conseguir calcular

    def _generate_suggestions(self, context: Dict[str, Any],
                              confidence: float) -> list:
        """
        Gera sugestões baseadas no contexto e confiança
        """
        suggestions = []

        tipo, tipo_conf = context['tipo']
        acao, acao_conf = context['acao']
        tema, tema_conf = context['tema']

        # Sugestões baseadas na confiança
        if tipo_conf < 0.6:
            suggestions.append("Considere especificar melhor o tipo de redação (dissertativa, narrativa, etc.)")

        if tema_conf == 0 and acao == 'exemplo':
            suggestions.append("Para um exemplo melhor, especifique o tema da redação")

        if acao == 'correcao' and acao_conf < 0.8:
            suggestions.append("Para correção, anexe o texto da redação")

        if confidence < 0.5:
            suggestions.append("Tente ser mais específico sobre o que precisa")

        return suggestions

    def _save_to_history(self, user_input: str, result: Dict[str, Any]):
        """
        Salva compilação no histórico para análise posterior
        """
        self.compilations_history.append({
            'timestamp': datetime.now().isoformat(),
            'input': user_input,
            'context': result['context'],
            'confidence': result['confidence'],
            'temperature_used': result['temperature']
        })

        # Mantém apenas os últimos 50 registros
        if len(self.compilations_history) > 50:
            self.compilations_history = self.compilations_history[-50:]

    def get_statistics(self) -> Dict[str, Any]:
        """
        Retorna estatísticas de uso do compilador (útil para TCC)
        """
        if not self.compilations_history:
            return {'message': 'Nenhuma compilação realizada ainda'}

        from collections import Counter

        # Extrai dados do histórico
        tipos = [entry['context']['tipo'][0] for entry in self.compilations_history]
        acoes = [entry['context']['acao'][0] for entry in self.compilations_history]
        confidences = [entry['confidence'] for entry in self.compilations_history]

        return {
            'total_compilations': len(self.compilations_history),
            'average_confidence': sum(confidences) / len(confidences),
            'most_common_types': Counter(tipos).most_common(3),
            'most_common_actions': Counter(acoes).most_common(3),
            'low_confidence_rate': sum(1 for c in confidences if c < 0.6) / len(confidences),
            'high_confidence_rate': sum(1 for c in confidences if c >= 0.8) / len(confidences)
        }


# =================================================================
# FUNÇÕES AUXILIARES PARA FACILITAR INTEGRAÇÃO
# =================================================================

def quick_compile(user_input: str, redacao_texto: Optional[str] = None) -> Dict[str, Any]:
    """
    Função de conveniência para compilação rápida

    Args:
        user_input: Input do usuário
        redacao_texto: Texto da redação (opcional)

    Returns:
        Resultado da compilação
    """
    compiler = RedacaoCompiler()
    return compiler.compile(user_input, redacao_texto)


def format_for_openai(compiled_result: Dict[str, Any]) -> Dict[str, Any]:
    """
    Formata resultado do compilador para usar diretamente com OpenAI API

    Args:
        compiled_result: Resultado do compilador

    Returns:
        Dict formatado para openai.chat.completions.create()
    """
    messages = []

    if compiled_result['system']:
        messages.append({
            "role": "system",
            "content": compiled_result['system']
        })

    messages.append({
        "role": "user",
        "content": compiled_result['prompt']
    })

    return {
        "model": "gpt-4",
        "messages": messages,
        "temperature": compiled_result['temperature'],
        "max_tokens": compiled_result['max_tokens']
    }


# =================================================================
# EXEMPLO DE USO
# =================================================================

if __name__ == "__main__":
    # Teste básico do compilador
    compiler = RedacaoCompiler()

    exemplos = [
        "Me ajuda com uma redação ENEM sobre meio ambiente",
        "Corrija minha redação dissertativa sobre tecnologia",
        "Quero feedback da minha redação do ensino médio",
        "Preciso de argumentos sobre educação no Brasil",
        "Como estruturar uma redação narrativa?"
    ]

    print("=== TESTE DO COMPILADOR DE REDAÇÕES ===\n")

    for i, exemplo in enumerate(exemplos, 1):
        print(f"TESTE {i}: {exemplo}")
        resultado = compiler.compile(exemplo)

        print(f"Tipo: {resultado['context']['tipo'][0]}")
        print(f"Ação: {resultado['context']['acao'][0]}")
        print(f"Nível: {resultado['context']['nivel'][0]}")
        print(f"Confiança: {resultado['confidence']:.2f}")
        print(f"Temperature: {resultado['temperature']}")
        print(f"Sistema: {resultado['system'][:100]}...")
        print("-" * 60)

    # Mostra estatísticas
    stats = compiler.get_statistics()
    print("\n=== ESTATÍSTICAS ===")
    for key, value in stats.items():
        print(f"{key}: {value}")