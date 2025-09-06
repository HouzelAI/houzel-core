<p align="center">
  <a href="https://houzel.com.br">
    <img src="https://github.com/HouzelAI/houzel/blob/main/public/assets/img/houzel-core-cover.png" />
  </a>
</p>

<p align="right">
  <a href="./README.md">Português</a> | <b>English</b>
</p>

# Houzel Essay Compiler

The **Houzel Essay Compiler** is a **Python module** that processes natural language instructions and transforms them into **optimized prompts**, lexical analyses, and semantic analyses for AI systems.
It acts as the **compilation and text analysis engine** of the **Houzel ecosystem**, used to generate structured feedback and automatic evaluations of essays.

This project is part of a **Computer Science Final Graduation Project**, focusing on the **compilation and text analysis layer**.

---

## Project Structure

```
compiler/
├── app.py               # Main application orchestrator
├── cli.py               # Command-line entry point
├── wiring.py            # Dependency injection and assembly
├── settings.py          # Static maps and instruction sets
│
├── domain/              # Contracts and simple implementations
│   ├── ports.py
│   ├── entities.py
│   ├── types.py
│   └── __init__.py
│
├── infra/               # Infrastructure resources
│   ├── history_repo_mem.py   # In-memory repository
│   ├── stopwords_pt.py       # Stopwords and connectors (PT-BR)
│   └── __init__.py
│
└── services/            # Specialized analyzers
    ├── lexical_analyzer.py
    ├── semantic_analyzer.py
    └── __init__.py
```

---

## Features

* **Context classification**:

  * Essay type (dissertative, narrative, descriptive, letter, article)
  * Education level (elementary, high school, higher education, exam prep)
  * Requested action (correction, feedback, structure, arguments, example)
  * Detected theme (environment, education, technology, etc.)

* **Lexical analysis**:

  * Word, sentence, and syllable counts
  * Flesch reading index adapted for Portuguese
  * Detection of stopwords and academic vocabulary
  * Usage of connectors

* **Semantic analysis**:

  * Detection of thesis, refutation, conclusion, and intervention proposal
  * Cohesion through connectors
  * Basic sentiment analysis (positive, negative, neutral)
  * Heuristic named entity recognition
  * Paragraph-level structure mapping

* **Automatic suggestions** based on analysis confidence

---

## Example Usage (Python)

```python
from compiler.wiring import build_app
from compiler.domain.types import CompileInput

app = build_app()
out = app.compile(CompileInput(
    user_input="Provide detailed FEEDBACK in the ENEM style",
    redacao_texto="Sample essay text with two paragraphs."
))

print(out.dict())
```

### Example Output (simplified)

```json
{
  "prompt": "Provide detailed FEEDBACK in the ENEM style\n\nESSAY TO EVALUATE:\nSample essay...",
  "system": "Follow ENEM criteria: competencies 1-5...",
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

## Command-Line Usage

```bash
# Run from the Houzel project root
python3 -m compiler.cli \
  --user_input "Provide detailed FEEDBACK in the ENEM style" \
  --redacao_texto "$(cat essay.txt)"
```

---

## Use Cases

* Correction of essays in **ENEM style** (Brazilian national exam)
* Structure suggestions for school texts
* Academic feedback at different education levels
* Integration with the **Houzel web application** (Laravel + PHP), by executing the compiler as a subprocess

---

## Technologies

* **Python 3.9+** (compatible with `typing.Optional` and `typing.List`)
* Modular architecture with **dependency injection**
* Seamless integration with the Houzel Laravel/PHP application

---

## License

The **Houzel Essay Compiler** is open source, licensed under the [MIT License](LICENSE.md).
