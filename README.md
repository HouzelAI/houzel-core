<p align="center">
  <a href="https://houzel.com.br">
    <img src="https://github.com/HouzelAI/houzel/blob/main/public/assets/img/houzel-core-cover.png" />
  </a>
</p>

<p align="right">
  <b>Português</b> | <a href="./README.en.md">English</a>
</p>

# Compilador de Redações

O **Compilador de Redações** é um módulo em **Python** responsável por processar instruções em linguagem natural e transformá-las em **prompts otimizados** para sistemas de IA.  
Ele atua como a **camada de análise e compilação** do ecossistema Houzel, sendo utilizado para gerar feedbacks estruturados em correções de redações.  

Este projeto faz parte do Trabalho de Conclusão de Curso em Ciência da Computação, representando a parte voltada à **compilação e análise textual**.  

---

## Visão Geral

Enquanto o **Houzel** (aplicação web) oferece a interface de chat e a experiência do usuário, o **Compilador** funciona como a **engine** por trás das interações:  

- Recebe uma entrada textual em linguagem natural  
- Analisa o contexto e a intenção (ex.: correção, feedback, sugestão)  
- Estrutura um prompt otimizado e pronto para consumo por modelos de linguagem  

Essa separação entre **aplicação** e **compilador** garante clareza acadêmica e modularidade no desenvolvimento.  

---

## Funcionalidades

- **Classificação do tipo de redação** (dissertativa, narrativa, argumentativa, etc.)  
- **Identificação do nível de ensino** (fundamental, médio ou superior)  
- **Detecção da ação desejada** (correção, feedback, sugestão ou exemplo)  
- **Geração de prompts otimizados** para modelos de IA (ex.: ChatGPT)  

---

## Exemplo de Uso

```python
from redacao_compiler import RedacaoCompiler

compiler = RedacaoCompiler()
result = compiler.compile("Me ajuda com redação ENEM")

print(result)
````

### Saída esperada

```json
{
  "prompt": "Texto otimizado para ChatGPT",
  "system": "Instruções de contexto para a IA",
  "temperature": 0.7
}
```

---

## Casos de Uso

* Correção de redação no estilo ENEM
* Sugestão de estrutura para narrativas escolares
* Feedback acadêmico para textos de nível superior
* Integração com aplicações de ensino/aprendizagem baseadas em IA

---

## Tecnologias

* **Python 3.9+**
* **Compatível com API do OpenAI ChatGPT**
* **Integração modular com a aplicação Houzel**

---

## Licença

O Compilador de Redações é open source, licenciado sob a [MIT License](LICENSE.md).
