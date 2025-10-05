# 🤖 Web Automation Agent - Automação Inteligente para Automatizadores

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Browser Use](https://img.shields.io/badge/Browser%20Use-Latest-orange.svg)](https://github.com/browser-use/browser-use)
[![Automation](https://img.shields.io/badge/Automation-Ready-brightgreen.svg)](#)

> **Automatize qualquer tarefa web com IA! Login, preenchimento de formulários, extração de dados, navegação complexa - tudo com comandos em linguagem natural. Perfeito para automatizadores, RPA e desenvolvedores que querem automação web inteligente.**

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

**Automatize qualquer site sem programar!** Este projeto combina **Inteligência Artificial** com automação web para executar tarefas complexas usando apenas comandos em linguagem natural. 

### 🚀 Para Automatizadores

- **Zero Código**: Descreva a tarefa em português e execute
- **Adaptável**: Funciona com qualquer site, mesmo com mudanças de layout
- **Inteligente**: IA entende contexto e toma decisões automaticamente
- **Robusto**: Sistema de retry e tratamento de erros
- **Escalável**: Execute múltiplas automações simultaneamente

### 🔧 Como Funciona

```
Você: "Faça login no site X e baixe os últimos 10 relatórios"
IA: Analisa → Planeja → Executa → Confirma
```

**Tecnologia:**
- **🧠 IA (LLMs)**: Interpreta comandos em linguagem natural
- **🎮 Playwright**: Controla navegador com precisão
- **🔄 Loop Inteligente**: Analisa → Planeja → Executa → Monitora

## ✨ Funcionalidades para Automatizadores

### 🎯 **Casos de Uso Reais**
- ✅ **Login Automático**: Acesse qualquer site com credenciais
- ✅ **Preenchimento de Formulários**: Cadastros, pesquisas, envios automáticos
- ✅ **Extração de Dados**: Coleta informações de tabelas, listas, relatórios
- ✅ **Navegação Complexa**: Cliques, rolagem, seleção de menus
- ✅ **Download de Arquivos**: Baixe documentos, imagens, relatórios
- ✅ **Monitoramento**: Verifique mudanças em sites automaticamente

### 🛠️ **Recursos Técnicos**
- ✅ **Zero Programação**: Comandos em português natural
- ✅ **IA Avançada**: OpenAI GPT, Google Gemini, Anthropic Claude
- ✅ **Adaptação Inteligente**: Funciona mesmo com mudanças no site
- ✅ **Screenshots Automáticos**: Captura evidências das ações
- ✅ **Retry Automático**: Tenta novamente em caso de falha
- ✅ **Logs Detalhados**: Acompanhe cada ação executada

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

## 📚 Exemplos Práticos para Automatizadores

### 🔐 **1. Automação de Login e Cadastro**
```python
from browser_use import Agent, ChatOpenAI

async def autenticacao_automatica():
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

### 📊 **2. Extração de Dados em Massa**
```python
async def coletar_dados():
    llm = ChatGoogle(model="gemini-flash-latest")
    
    task = """
    Vá para https://news.ycombinator.com e extraia:
    - Título dos 5 posts mais votados
    - Número de comentários
    - Pontos de cada post
    - Salve em arquivo CSV
    """
    
    agent = Agent(task=task, llm=llm)
    result = await agent.run()
    return result
```

### 📝 **3. Preenchimento Automático de Formulários**
```python
async def preenchimento_automatico():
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

### 💼 **4. Automação Empresarial - Relatórios**
```python
async def relatorios_automaticos():
    llm = ChatOpenAI(model="gpt-4o-mini")
    
    task = """
    Sistema ERP - Automação de Relatórios:
    1. Faça login no sistema ERP
    2. Navegue até "Relatórios Financeiros"
    3. Gere relatório do mês anterior
    4. Baixe em PDF
    5. Envie por email para: financeiro@empresa.com
    """
    
    agent = Agent(task=task, llm=llm)
    await agent.run()
```

### 🛒 **5. Automação de E-commerce**
```python
async def monitoramento_precos():
    llm = ChatGoogle(model="gemini-flash-latest")
    
    task = """
    Monitoramento de Preços:
    1. Acesse https://mercadolivre.com.br
    2. Procure por "iPhone 15"
    3. Ordene por menor preço
    4. Capture os 10 menores preços
    5. Salve em planilha Excel
    6. Envie alerta se preço < R$ 3000
    """
    
    agent = Agent(task=task, llm=llm)
    await agent.run()
```

## 🎯 **Casos de Uso para Automatizadores**

### 💼 **Automação Empresarial**
- **Relatórios Automáticos**: Gere e envie relatórios diários/semanais
- **Migração de Dados**: Transfira dados entre sistemas
- **Backup de Informações**: Extraia e salve dados importantes
- **Monitoramento**: Acompanhe mudanças em sites críticos

### 🛒 **E-commerce e Vendas**
- **Monitoramento de Preços**: Acompanhe concorrentes
- **Cadastro de Produtos**: Adicione produtos em massa
- **Gestão de Estoque**: Atualize disponibilidade automaticamente
- **Análise de Concorrência**: Colete dados de mercado

### 📊 **Marketing Digital**
- **Gestão de Redes Sociais**: Publique conteúdo automaticamente
- **Email Marketing**: Cadastre leads e segmentos
- **SEO e Analytics**: Monitore rankings e métricas
- **Lead Generation**: Capture informações de contato

### 🏢 **Administrativo**
- **Processamento de Documentos**: Preencha formulários em massa
- **Integração de Sistemas**: Conecte APIs e bancos de dados
- **Gestão de Clientes**: Atualize informações automaticamente
- **Compliance**: Execute verificações e auditorias

## 💡 **Vantagens para Automatizadores**

| **Tradicional** | **Com IA** |
|---|---|
| ❌ Código fixo | ✅ Linguagem natural |
| ❌ Quebra com mudanças | ✅ Adaptação automática |
| ❌ Manutenção complexa | ✅ Autocorreção |
| ❌ Limitado a sites específicos | ✅ Funciona em qualquer site |
| ❌ Tempo de desenvolvimento alto | ✅ Implementação rápida |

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