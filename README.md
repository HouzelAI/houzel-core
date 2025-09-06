<p align="center">
  <a href="https://houzel.com.br">
    <img src="https://github.com/HouzelAI/houzel/blob/main/public/assets/img/houzel-core-cover.png" />
  </a>
</p>

<p align="right">
  <b>Português</b> | <a href="./README.en.md">English</a>
</p>

# Compilador de Redações — Houzel

O **Compilador de Redações da Houzel** é um módulo em **Python** que processa instruções em linguagem natural e as transforma em **prompts otimizados**, análises léxicas e análises semânticas para sistemas de IA.
Ele atua como a **engine de compilação e análise textual** do ecossistema **Houzel**, sendo usado para gerar feedback estruturado e avaliações automáticas de redações.

Este projeto é parte do **Trabalho de Conclusão de Curso em Ciência da Computação**, focado na camada de **compilação e análise textual**.

---

## Estrutura do Projeto

```
compiler/
├── app.py               # Orquestrador principal da aplicação
├── cli.py               # Ponto de entrada via linha de comando
├── wiring.py            # Montagem das dependências (injeção)
├── settings.py          # Configurações estáticas (mapas e instruções)
│
├── domain/              # Contratos e implementações simples
│   ├── ports.py
│   ├── entities.py
│   ├── types.py
│   └── __init__.py
│
├── infra/               # Recursos de infraestrutura
│   ├── history_repo_mem.py   # Repositório em memória
│   ├── stopwords_pt.py       # Stopwords e conectivos PT-BR
│   └── __init__.py
│
└── services/            # Analisadores especializados
    ├── lexical_analyzer.py
    ├── semantic_analyzer.py
    └── __init__.py
```

---

## Funcionalidades

* **Classificação de contexto**:

  * Tipo de redação (dissertativa, narrativa, descritiva, carta, artigo)
  * Nível de ensino (fundamental, médio, superior, concurso)
  * Ação solicitada (correção, feedback, estrutura, argumentos, exemplo)
  * Tema aproximado (meio ambiente, educação, tecnologia, etc.)

* **Análise léxica**:

  * Contagem de palavras, sentenças e sílabas
  * Índice Flesch adaptado para PT-BR
  * Identificação de stopwords e vocabulário acadêmico
  * Uso de conectivos

* **Análise semântica**:

  * Detecção de tese, refutação, conclusão e proposta de intervenção
  * Coesão por conectivos
  * Sentimento lexical básico (positivo, negativo, neutro)
  * Entidades nomeadas heurísticas
  * Estrutura por parágrafo

* **Sugestões automáticas** com base na confiança da análise

---

## Exemplo de Uso em Python

```python
from compiler.wiring import build_app
from compiler.domain.types import CompileInput

app = build_app()
out = app.compile(CompileInput(
    user_input="Forneça FEEDBACK detalhado no padrão ENEM",
    redacao_texto="Texto de teste da redação com dois parágrafos."
))

print(out.dict())
```

### Saída (exemplo simplificado)

```json
{
  "prompt": "Forneça FEEDBACK detalhado no padrão ENEM\n\nREDAÇÃO PARA AVALIAR:\nTexto de teste...",
  "system": "Siga critérios do ENEM: competências 1-5...",
  "temperature": 0.25,
  "context": {
    "tipo": ["dissertativa", 0.9],
    "nivel": ["medio", 0.8],
    "acao": ["feedback", 0.9],
    "tema": [null, 0.0]
  },
  "analise_lexica": { ... },
  "analise_semantica": { ... },
  "resumo_avaliacao": { ... }
}
```

---

## Uso via Linha de Comando

```bash
# Rodando na raiz do projeto Houzel
python3 -m compiler.cli \
  --user_input "Forneça FEEDBACK detalhado no padrão ENEM" \
  --redacao_texto "$(cat redacao.txt)"
```

---

## Casos de Uso

* Correção de redações no estilo ENEM
* Sugestões de estrutura para textos escolares
* Feedback acadêmico em diferentes níveis de ensino
* Integração com a aplicação web **Houzel** (Laravel + PHP), via execução do compilador em subprocesso

---

## Tecnologias

* **Python 3.9+** (compatível com `typing.Optional` e `typing.List`)
* Estrutura modular com **injeção de dependências**
* Integração transparente com a aplicação Houzel em Laravel/PHP

---

## Licença

O **Compilador de Redações da Houzel** é open source, licenciado sob a [MIT License](LICENSE.md).
