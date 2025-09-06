<p align="center">
  <a href="https://houzel.com.br">
    <img src="https://github.com/HouzelAI/houzel/blob/main/public/assets/img/houzel-core-cover.png" />
  </a>
</p>

<p align="right">
  <a href="./README.md">Português</a> | <b>English</b>
</p>

# Essay Compiler

The **Essay Compiler** is a **Python module** designed to process natural language instructions and transform them into **optimized prompts** for AI systems.  
It acts as the **analysis and compilation layer** of the Houzel ecosystem, powering structured feedback for essay correction.  

This project is part of a **Computer Science undergraduate thesis**, representing the component focused on **compilation and textual analysis**.  

---

## Overview

While **Houzel** (the web application) provides the chat interface and user experience, the **Compiler** works as the **engine** behind the interactions:  

- Receives a natural language input  
- Analyzes context and intent (e.g., correction, feedback, suggestion)  
- Outputs an optimized prompt ready to be consumed by language models  

This separation between **application** and **compiler** ensures academic clarity and modular development.  

---

## Features

- **Classification of essay type** (expository, narrative, argumentative, etc.)  
- **Identification of education level** (elementary, high school, or higher education)  
- **Detection of the desired action** (correction, feedback, suggestion, or example)  
- **Prompt optimization** for AI models (e.g., ChatGPT)  

---

## Usage Example

```python
from redacao_compiler import RedacaoCompiler

compiler = RedacaoCompiler()
result = compiler.compile("Help me with an ENEM essay")

print(result)
````

### Expected Output

```json
{
  "prompt": "Optimized text for ChatGPT",
  "system": "Context instructions for the AI",
  "temperature": 0.7
}
```

---

## Use Cases

* Correction of ENEM-style essays
* Suggestions for narrative structures in schools
* Academic feedback for higher education essays
* Integration with AI-powered learning and teaching applications

---

## Tech Stack

* **Python 3.9+**
* **Compatible with OpenAI ChatGPT API**
* **Modular integration with Houzel application**

---

## License

The Essay Compiler is open source, licensed under the [MIT License](LICENSE.md).
