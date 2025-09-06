# Recursos léxicos/semânticos simples para PT-BR (sem dependências externas)

# Stopwords essenciais (enxuto, expandível)
STOPWORDS_PT = {
    'a','o','as','os','um','uma','uns','umas','de','do','da','dos','das',
    'em','no','na','nos','nas','por','para','com','sem','entre','sobre',
    'e','ou','mas','porque','que','se','como','já','também','não','sim',
    'é','foi','era','são','ser','estar','há','teve','tinha','ter','ao','à','às','aos'
}

# Conectivos por categoria
CONECTIVOS = {
    'introducao': {'primeiramente','antes de mais nada','em primeiro lugar','preliminarmente'},
    'desenvolvimento': {'além disso','ademais','outrossim','inclusive','do mesmo modo','de igual modo'},
    'contraste': {'porém','todavia','contudo','no entanto','entretanto','não obstante'},
    'causa': {'porque','pois','visto que','uma vez que','em razão de'},
    'consequencia': {'portanto','assim','logo','dessarte','destarte','dessa forma'},
    'conclusao': {'conclui-se','em conclusão','em síntese','sendo assim','por fim','finalmente'}
}

# Léxico “mais acadêmico” (lista curta e didática; expanda conforme quiser)
LEXICO_ACADEMICO = {
    'entretanto','todavia','contudo','portanto','destarte','dessarte',
    'ademais','outrossim','mormente','consubstancia','sopesar'
}

# Marcadores discursivos (para semântica)
MARC_TES   = {'defendo','sustento','tese','argumento que','posiciono-me','sou de opinião'}
MARC_REFUT = {'por outro lado','em contrapartida','embora','a despeito','não obstante'}
MARC_CONC  = {'conclui-se','portanto','em suma','em síntese','logo','dessa forma'}
MARC_INTERV = {'proposta','intervenção','sugere-se','propõe-se','medida','política pública','campanha'}

# Léxicos rasos de polaridade (opcionalmente usados na semântica)
SENT_POS = {'importante','relevante','eficaz','positivo','melhora','progresso','benefício'}
SENT_NEG = {'grave','problemático','negativo','piora','retrocesso','prejuízo'}
