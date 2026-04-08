# Espaço Você 🌿✨
**Projeto desenvolvido para o Estacio Experience 2026.**

**Um refúgio digital para encontrar seu Ikigai com Inteligência Artificial.**

[![Reflex](https://img.shields.io/badge/Framework-Reflex-blueviolet)](https://reflex.dev/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![AI](https://img.shields.io/badge/AI-Groq%20%2F%20Gemini-green)](https://console.groq.com/)

O **Espaço Você** é uma plataforma de desenvolvimento pessoal projetada para guiar você na descoberta do seu **Ikigai** — o seu "propósito de viver". Combinando a sabedoria milenar japonesa com tecnologia de ponta em IA, o app oferece um ambiente zen e interativo para reflexão profunda.

---

## 🌸 O que é o Espaço Você?

O app utiliza o conceito de **Ikigai**, que busca o equilíbrio entre quatro áreas fundamentais da vida:
- ❤️ **O que você ama** (Paixão)
- 💪 **No que você é bom** (Talento)
- 🌍 **O que o mundo precisa** (Missão)
- 💰 **Pelo que você pode ser pago** (Vocação)

Através de um mentor de IA especializado, o Espaço Você analisa suas respostas, sentimentos e reflexões diárias para sugerir caminhos, projetos e insights que conectem esses pontos.

---

## 🚀 Funcionalidades Principais

- **🎭 Onboarding Guiado**: Um fluxo passo-a-passo para definir os pilares do seu Ikigai logo no primeiro acesso.
- **📊 Dashboard Zen**: Visualização dinâmica e animada do seu diagrama Ikigai com diferentes temas (Zen Rose, Hacker, Low Dark, Light).
- **🧘 Trilha de Jornada**: Acompanhe seu progresso através de uma trilha visual de "Sessões de Reflexão".
- **🤖 Mentor IA Contextual**: Converse com uma IA que conhece seu perfil Ikigai e lê seus últimos insights para dar conselhos personalizados.
- **📝 Diário de Insights**: Espaço para registrar suas epifanias diárias, que servem de "memória" para o mentor.
- **🎭 Análise de Sentimentos**: Antes de cada conversa, o app entende seu humor para adaptar o tom do mentor.
- **🔐 Autenticação Google**: Login seguro e simplificado via Firebase Integration.
- **🐘 Backend Robusto**: Banco de dados PostgreSQL com busca vetorial (pgvector) para uma inteligência ainda mais profunda.

---

## 🛠️ Tecnologias

- **Full-stack**: [Reflex](https://reflex.dev/) (Framework Python puro para Web)
- **IA/LLM**: Groq (Llama 3.3) & Google Gemini
- **Banco de Dados**: PostgreSQL com [pgvector](https://github.com/pgvector/pgvector)
- **Auth**: Firebase Google Auth
- **Estilização**: Tailwind CSS v4 + Framer Motion (via Reflex)

---

## 💻 Como Rodar Localmente

### Pré-requisitos
- **Python 3.10 ou superior**
- **Docker** (para o banco de dados)
- **Chaves de API**: Groq, Google AI e Firebase.

### Passo a Passo

1. **Clonar o Repositório**:
   ```bash
   git clone https://github.com/seu-usuario/espaco-voce.git
   cd espaco-voce
   ```

2. **Configurar Ambiente Virtual**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r App/requirements.txt
   ```

3. **Configurar Variáveis de Ambiente**:
   Copie o arquivo de exemplo e preencha as suas chaves:
   ```bash
   cp .env.example .env
   # Edite o arquivo .env com suas chaves (Groq, Firebase, etc.)
   ```

4. **Subir o Banco de Dados (Docker)**:
   ```bash
   docker-compose up -d
   ```

5. **Executar a Aplicação**:
   ```bash
   cd App
   reflex run
   ```
   A aplicação estará disponível em `http://localhost:3000`.

---

## 📁 Estrutura do Projeto

```text
.
├── App/                # Código principal do Reflex (Frontend & UI)
│   ├── App/            # Páginas e Componentes
│   └── assets/         # Imagens e Estilos
├── Backend/            # Lógica de IA, Banco de Dados e Auth
├── FireBase/           # Configurações do Firebase
├── SQL/                # Scripts de migração e dump
├── docker-compose.yml  # Configuração do PostgreSQL
└── .env                # Variáveis sensíveis (não subir ao Git)
```

---

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se à vontade para explorar e evoluir seu próprio Ikigai!

---
*Criado com ❤️ para promover o bem-estar e o propósito.* 🌿✨
