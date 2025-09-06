# redacao_compiler/settings.py

# Tipos de redação e palavras-chave
MAPAS_TIPOS = {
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

# Níveis de ensino
MAPAS_NIVEIS = {
    'fundamental': ['fundamental', '6º', '7º', '8º', '9º', 'sexto',
                    'sétimo', 'oitavo', 'nono', 'anos iniciais', 'anos finais'],
    'medio': ['médio', 'ensino médio', '1º', '2º', '3º', 'primeiro',
              'segundo', 'terceiro', 'enem', 'vestibular', 'pré-vestibular'],
    'superior': ['superior', 'faculdade', 'universidade', 'graduação',
                 'pós-graduação', 'mestrado', 'doutorado', 'acadêmico'],
    'concurso': ['concurso', 'público', 'seleção', 'processo seletivo',
                 'prova', 'certame']
}

# Ações do usuário
MAPAS_ACOES = {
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

# Temas do ENEM
MAPAS_TEMAS = {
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

# Instruções por tipo de redação
INSTR_TIPO = {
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

# Instruções por nível de ensino
INSTR_NIVEL = {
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

# Instruções por ação
INSTR_ACAO = {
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

# Instruções por tema
INSTR_TEMA = {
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
