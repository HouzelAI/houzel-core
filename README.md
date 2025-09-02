# 📘 Compilador Inteligente para Redações  

Um módulo que **otimiza automaticamente prompts para o ChatGPT**, focado em redações e produções textuais.  

---

## ✨ Funcionalidades  

- 📑 **Detecção do tipo de redação** (dissertativa, narrativa, argumentativa, etc.)  
- 🎓 **Reconhecimento do nível de ensino** (fundamental, médio ou superior)  
- 📝 **Identificação da ação desejada** (correção, feedback, sugestão ou exemplo)  
- 🤖 **Otimização de prompts** para gerar instruções mais eficazes ao ChatGPT  

---

## 🚀 Como usar  

```python
from redacao_compiler import RedacaoCompiler

compiler = RedacaoCompiler()
result = compiler.compile("Me ajuda com redação ENEM")

# Você pode usar os valores retornados diretamente na chamada da API do ChatGPT:
# result['prompt']
# result['system']
# result['temperature']


```

📦 Saída esperada

```
{
  "prompt": "Texto otimizado para ChatGPT",
  "system": "Instruções de contexto para a IA",
  "temperature": 0.7
}

```

📚 Exemplos de uso

- ✅ Correção de redação para ENEM
- ✅ Sugestão de estrutura para uma narrativa escolar
- ✅ Feedback acadêmico para nível superior

🛠️ Tecnologias

- 🐍 Python 3.9+
- 🔗 Compatível com a API do OpenAI ChatGPT

