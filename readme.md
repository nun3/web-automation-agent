# 🤖 Web Automation Agent - Automação Web com IA

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Browser Use](https://img.shields.io/badge/Browser%20Use-Latest-orange.svg)](https://github.com/browser-use/browser-use)

> **Automação web inteligente usando a biblioteca Browser Use com Inteligência Artificial para executar tarefas complexas no navegador automaticamente.**

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação](#-instalação)
- [Configuração](#-configuração)
- [Uso](#-uso)
- [Exemplos](#-exemplos)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Documentação](#-documentação)
- [Contribuindo](#-contribuindo)
- [Licença](#-licença)

## 🎯 Sobre o Projeto

Este projeto implementa automação web inteligente usando a biblioteca **Browser Use** (open source) combinada com modelos de IA (LLMs) para executar tarefas complexas em navegadores web de forma autônoma.

### Como Funciona

O Browser Use combina:
- **🧠 Inteligência Artificial** (LLMs) para interpretar tarefas em linguagem natural
- **🎮 Automação de Navegador** (Playwright) para controlar ações no navegador
- **🔄 Sistema de Loop** que analisa, planeja e executa ações automaticamente

## ✨ Funcionalidades

- ✅ **Automação Web Inteligente**: Execute tarefas complexas usando linguagem natural
- ✅ **Biblioteca Browser Use**: Utiliza a ferramenta open source Browser Use
- ✅ **Múltiplos Modelos de IA**: Suporte para OpenAI, Google Gemini, Anthropic Claude
- ✅ **Navegação Automática**: O agente navega e interage com sites automaticamente
- ✅ **Extração de Dados**: Capture informações de páginas web
- ✅ **Formulários Automáticos**: Preenchimento e envio de formulários
- ✅ **Screenshots e Análise**: Captura visual do estado da página
- ✅ **Tratamento de Erros**: Sistema robusto com retry automático

## 🔧 Pré-requisitos

- **Python 3.11+**
- **Chave API** de um provedor de LLM:
  - [Google Gemini](https://aistudio.google.com/app/u/1/apikey?pli=1) (Gratuito - Recomendado)
  - [OpenAI](https://platform.openai.com/api-keys)
  - [Anthropic Claude](https://console.anthropic.com/)

## 🚀 Instalação

### 1. Clone o Repositório

    ```bash
git clone https://github.com/seu-usuario/web-automation-agent.git
cd web-automation-agent
    ```

### 2. Criar Ambiente Virtual

    ```bash
# Usando uv (Recomendado)
uv venv --python 3.12

# Ou usando venv padrão
python -m venv .venv
```

### 3. Ativar Ambiente Virtual

```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 4. Instalar Dependências

```bash
# Instalar browser-use e dependências
pip install browser-use python-dotenv

# Instalar Playwright e Chromium
pip install playwright
playwright install chromium --with-deps
```

## ⚙️ Configuração

### 1. Criar Arquivo .env

Crie um arquivo `.env` na raiz do projeto:

    ```bash
# Para Windows
echo. > .env

# Para Mac/Linux
touch .env
```

### 2. Configurar Chave API

Adicione sua chave API no arquivo `.env`:

```env
# Google Gemini (Gratuito - Recomendado)
GEMINI_API_KEY=sua_chave_gemini_aqui

# OpenAI
OPENAI_API_KEY=sua_chave_openai_aqui

# Anthropic Claude
ANTHROPIC_API_KEY=sua_chave_anthropic_aqui
```

## 💻 Uso

### Exemplo Básico

```python
from browser_use import Agent, ChatGoogle
from dotenv import load_dotenv
import asyncio

load_dotenv()

async def main():
    # Configurar modelo de IA
    llm = ChatGoogle(model="gemini-flash-latest")
    
    # Definir tarefa
    task = "Encontre o post número 1 no Show HN"
    
    # Criar e executar agente
    agent = Agent(task=task, llm=llm)
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())
```

### Executar o Agente

```bash
python agente.py
```

## 📚 Exemplos

### 1. Automação de Login e Cadastro

```python
from browser_use import Agent, ChatOpenAI

async def login_and_register():
    llm = ChatOpenAI(model="gpt-4o-mini")
    
    task = """
    Acesse https://bibliotechapp.vercel.app/login e execute:
    1. Faça login com email: user@example.com, senha: 123456
    2. Cadastre um novo livro
    3. Confirme se foi cadastrado com sucesso
    """
    
    agent = Agent(task=task, llm=llm)
    await agent.run()
```

### 2. Extração de Dados

```python
async def extract_data():
    llm = ChatGoogle(model="gemini-flash-latest")
    
    task = """
    Vá para https://news.ycombinator.com e extraia:
    - Título dos 5 posts mais votados
    - Número de comentários
    - Pontos de cada post
    """
    
    agent = Agent(task=task, llm=llm)
    result = await agent.run()
    return result
```

### 3. Preenchimento de Formulários

```python
async def fill_forms():
    llm = ChatAnthropic(model='claude-3-5-sonnet-20241022')
    
    task = """
    Acesse um formulário de contato e preencha:
    - Nome: João Silva
    - Email: joao@example.com
    - Mensagem: Teste de automação
    - Envie o formulário
    """
    
    agent = Agent(task=task, llm=llm)
    await agent.run()
```

## 📁 Estrutura do Projeto

```
web-automation-agent/
├── agente.py                 # Script principal do agente
├── .env                      # Variáveis de ambiente (não versionado)
├── .venv/                    # Ambiente virtual (não versionado)
├── README.md                 # Este arquivo
├── readme.md                 # Guia de início rápido
├── browser-use-internals.md  # Documentação técnica interna
├── ambientes-virtuais.md     # Guia sobre ambientes virtuais
└── requirements.txt          # Dependências do projeto (gerado automaticamente)
```

## 📖 Documentação

### Arquivos de Documentação Incluídos

- **[Guia de Início Rápido](readme.md)**: Tutorial passo-a-passo para começar
- **[Como Funciona Internamente](browser-use-internals.md)**: Arquitetura e funcionamento detalhado
- **[Ambientes Virtuais](ambientes-virtuais.md)**: Guia completo sobre ambientes virtuais Python

### Recursos Externos

- 📖 [Documentação Oficial Browser Use](https://docs.browser-use.com/)
- 🐛 [Reportar Problemas](https://github.com/browser-use/browser-use/issues)
- 💬 [Comunidade Discord](https://discord.gg/browser-use)
- 🌟 [Repositório Oficial](https://github.com/browser-use/browser-use)

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. **Fork** o projeto
2. **Crie** uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. **Commit** suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. **Push** para a branch (`git push origin feature/AmazingFeature`)
5. **Abra** um Pull Request

### Diretrizes de Contribuição

- Use ambientes virtuais para desenvolvimento
- Siga as convenções de código Python (PEP 8)
- Adicione testes para novas funcionalidades
- Atualize a documentação conforme necessário
- Use mensagens de commit descritivas

## 🛠️ Tecnologias Utilizadas

- **[Browser Use](https://github.com/browser-use/browser-use)** (Open Source): Framework de automação web com IA
- **[Playwright](https://playwright.dev/)** (Open Source): Automação de navegador
- **[Python 3.11+](https://python.org)** (Open Source): Linguagem de programação
- **[OpenAI GPT](https://openai.com/)**: Modelo de IA (opcional)
- **[Google Gemini](https://ai.google.dev/)**: Modelo de IA (opcional)
- **[Anthropic Claude](https://anthropic.com/)**: Modelo de IA (opcional)

## 🌟 Open Source

Este projeto é **100% open source** e utiliza tecnologias abertas:

- ✅ **Licença MIT**: Permite uso comercial e modificação
- ✅ **Browser Use**: Framework open source para automação web
- ✅ **Playwright**: Automação de navegador open source
- ✅ **Python**: Linguagem de programação open source
- ✅ **Contribuições**: Aceitamos pull requests e issues

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

### Sobre a Licença MIT

A licença MIT é uma das licenças de código aberto mais permissivas, permitindo:
- ✅ Uso comercial
- ✅ Modificação
- ✅ Distribuição
- ✅ Uso privado
- ✅ Sublicenciamento

**Única restrição**: Manter o aviso de copyright e a licença nos arquivos.

## 🙏 Agradecimentos

- [Browser Use](https://github.com/browser-use/browser-use) - Framework principal
- [Playwright](https://playwright.dev/) - Automação de navegador
- Comunidade de desenvolvedores Python

---

**⭐ Se este projeto te ajudou, considere dar uma estrela!**

---

*Desenvolvido com ❤️ usando Browser Use e Python*