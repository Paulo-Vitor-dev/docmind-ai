# 🧠 DocMind AI

> Plataforma de análise inteligente de documentos utilizando **Python, FastAPI e Inteligência Artificial**.

O **DocMind AI** é uma aplicação Full Stack em desenvolvimento criada para realizar o processamento e a análise estruturada de documentos utilizando **Large Language Models (LLMs)**.

A aplicação permite enviar arquivos **PDF ou TXT**, extrair automaticamente seu conteúdo e utilizar Inteligência Artificial para identificar informações relevantes, transformando textos não estruturados em dados organizados e retornados através de uma **API REST em formato JSON**.

O projeto está sendo desenvolvido com foco em arquitetura organizada, processamento de documentos, integração com modelos de IA, engenharia de prompts, validação de dados e, futuramente, indexação e busca semântica.

---

## 🚧 Status do projeto

**Em desenvolvimento.**

O projeto está sendo construído incrementalmente, com novas funcionalidades sendo adicionadas e documentadas ao longo do desenvolvimento.

---

## 🎯 Objetivo

O objetivo do DocMind AI é transformar documentos não estruturados em informações estruturadas que possam ser utilizadas por outras aplicações.

O fluxo principal da aplicação é:

```text
PDF / TXT
    ↓
FastAPI
    ↓
Validação do arquivo
    ↓
Extração de texto
    ↓
LLM
    ↓
Prompt Engineering
    ↓
Extração estruturada
    ↓
Pydantic
    ↓
JSON
```

A aplicação está sendo preparada especialmente para cenários envolvendo documentos **legais, normativos, administrativos e empresariais**.

---

## ✨ Funcionalidades implementadas

Atualmente o DocMind AI possui:

* Upload de documentos `.txt` e `.pdf`
* Validação do formato dos arquivos
* Limite de tamanho para uploads
* Extração de texto de arquivos TXT
* Extração de conteúdo de PDFs
* API REST desenvolvida com FastAPI
* Documentação automática da API com Swagger
* Integração com LLM através da API do Gemini
* Engenharia de prompt para análise documental
* Extração estruturada de informações
* Validação da resposta da IA utilizando Pydantic
* Tratamento de erros durante processamento
* Retorno das análises em JSON estruturado

---

## 🤖 Análise com Inteligência Artificial

Depois da extração do conteúdo do documento, o texto é enviado ao modelo de IA com instruções específicas para identificar informações relevantes.

Atualmente são extraídos campos como:

```json
{
  "document_type": "Tipo do documento",
  "title": "Título ou identificação",
  "summary": "Resumo do documento",
  "parties": [],
  "dates": [],
  "monetary_values": [],
  "obligations": [],
  "risk_points": []
}
```

A resposta produzida pelo LLM é validada através de um **schema Pydantic** antes de ser retornada pela API.

Isso permite manter uma estrutura de dados consistente mesmo utilizando um modelo generativo.

---

## 🧠 Prompt Engineering

O DocMind AI utiliza prompts específicos para orientar o modelo durante a análise.

Entre as regras utilizadas estão:

* analisar somente o conteúdo fornecido;
* evitar a criação de informações inexistentes;
* identificar entidades relevantes;
* identificar datas;
* identificar valores monetários;
* identificar obrigações;
* identificar possíveis pontos de atenção;
* produzir resultados estruturados;
* retornar dados compatíveis com o schema da aplicação.

Os prompts serão continuamente avaliados e aprimorados conforme o projeto evoluir.

---

## 🛠️ Tecnologias utilizadas

### Backend

* Python
* FastAPI
* Pydantic
* Uvicorn
* PyPDF
* python-multipart
* python-dotenv

### Inteligência Artificial

* Gemini API
* Google GenAI SDK
* Large Language Models (LLMs)
* Prompt Engineering
* Structured Output
* Extração estruturada de informações

### Desenvolvimento e API

* REST API
* Swagger / OpenAPI
* Git
* GitHub

### Frontend

O frontend será desenvolvido utilizando:

* React
* TypeScript

> O desenvolvimento da interface ainda será iniciado.

---

## 📂 Estrutura atual do projeto

```text
docmind-ai/
│
├── backend/
│   │
│   ├── app/
│   │   │
│   │   ├── routers/
│   │   │   └── documents.py
│   │   │
│   │   ├── schemas/
│   │   │   └── document_analysis.py
│   │   │
│   │   ├── services/
│   │   │   ├── ai_service.py
│   │   │   └── document_extractor.py
│   │   │
│   │   └── main.py
│   │
│   ├── .env.example
│   └── requirements.txt
│
├── docs/
│
├── frontend/
│
├── .gitignore
└── README.md
```

---

## 🔌 Endpoints atuais

### Verificar API

```http
GET /
```

Retorna uma mensagem confirmando que a API está funcionando.

---

### Processar documento

```http
POST /documents/upload
```

Recebe um arquivo PDF ou TXT, valida o documento e realiza a extração do conteúdo.

Exemplo de resposta:

```json
{
  "message": "Documento processado com sucesso!",
  "filename": "documento.pdf",
  "content_type": "application/pdf",
  "size_bytes": 77828,
  "characters": 4585,
  "text": "Conteúdo extraído do documento..."
}
```

---

### Analisar documento com IA

```http
POST /documents/analyze
```

Recebe um documento, extrai seu conteúdo e envia o texto para análise utilizando um LLM.

Exemplo:

```json
{
  "message": "Documento analisado com sucesso!",
  "filename": "contrato.txt",
  "analysis": {
    "document_type": "Contrato de Prestação de Serviços",
    "title": "Contrato nº 25/2026",
    "summary": "Contrato para prestação de serviços de desenvolvimento de software.",
    "parties": [
      "Empresa Alpha Ltda.",
      "Empresa Beta Tecnologia Ltda."
    ],
    "dates": [
      "10 de agosto de 2026",
      "10 de fevereiro de 2027"
    ],
    "monetary_values": [
      "R$ 18.500,00"
    ],
    "obligations": [
      "Entrega do sistema até o encerramento do contrato."
    ],
    "risk_points": [
      "Possibilidade de aplicação de multa em caso de atraso."
    ]
  }
}
```

---

# 🚀 Executando o projeto

## 1. Clone o repositório

```bash
git clone https://github.com/Paulo-Vitor-dev/docmind-ai.git
```

Entre na pasta:

```bash
cd docmind-ai/backend
```

---

## 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### Linux/macOS

```bash
source .venv/bin/activate
```

---

## 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 4. Configure as variáveis de ambiente

Utilize:

```text
.env.example
```

como referência e crie:

```text
.env
```

Configure as variáveis necessárias:

```env
GEMINI_API_KEY=sua_chave_aqui
GEMINI_MODEL=seu_modelo_aqui
```

> ⚠️ Nunca publique sua API Key. O arquivo `.env` está ignorado pelo Git e não deve ser enviado ao repositório.

---

## 5. Execute o backend

Dentro da pasta:

```text
backend/
```

execute:

```bash
uvicorn app.main:app --reload
```

A API estará disponível em:

```text
http://127.0.0.1:8000
```

---

## 📚 Swagger

A documentação interativa da API pode ser acessada em:

```text
http://127.0.0.1:8000/docs
```

Através do Swagger é possível testar diretamente os endpoints de upload e análise de documentos.

---

# 🗺️ Roadmap

### Backend e processamento

* [x] Estrutura inicial do FastAPI
* [x] API REST
* [x] Upload de TXT
* [x] Upload de PDF
* [x] Validação de arquivos
* [x] Extração de TXT
* [x] Extração de PDF
* [x] Tratamento básico de erros

### Inteligência Artificial

* [x] Integração com LLM
* [x] Integração com Gemini
* [x] Prompt para análise documental
* [x] Extração estruturada
* [x] Schema com Pydantic
* [ ] Refinamento dos prompts
* [ ] Avaliação automática das extrações
* [ ] Métricas de qualidade
* [ ] Testes com diferentes categorias de documentos

### Dados e busca

* [ ] Persistência dos documentos
* [ ] Banco de dados
* [ ] Chunking de documentos
* [ ] Embeddings
* [ ] Banco de dados vetorial
* [ ] Busca semântica
* [ ] RAG (Retrieval-Augmented Generation)

### Frontend

* [ ] Configuração do React + TypeScript
* [ ] Interface para upload de documentos
* [ ] Visualização da análise
* [ ] Histórico de documentos
* [ ] Estados de carregamento e erro
* [ ] Integração Front-End/Back-End
* [ ] Interface responsiva

### Qualidade

* [ ] Testes unitários
* [ ] Testes de integração
* [ ] Dataset de avaliação
* [ ] Métricas de precisão da extração
* [ ] Avaliação de qualidade dos prompts

---

## 🔮 Próximas etapas

As próximas versões do projeto irão explorar conceitos como:

**Testes de IA → Métricas de Qualidade → Persistência → Chunking → Embeddings → Busca Semântica → RAG → React**

O objetivo é evoluir o DocMind AI de uma API de análise de documentos para uma plataforma completa de processamento e consulta inteligente de informações.

---

## 🔐 Segurança

Informações sensíveis, como chaves de APIs, são armazenadas utilizando variáveis de ambiente.

Arquivos como:

```text
.env
```

não devem ser versionados.

O repositório disponibiliza apenas:

```text
.env.example
```

como referência para configuração do ambiente.

---

## 👨‍💻 Autor

**Paulo Vitor Brandão de Santana**

Estudante de Análise e Desenvolvimento de Sistemas com foco em Desenvolvimento Full Stack e Inteligência Artificial.

GitHub: [Paulo-Vitor-dev](https://github.com/Paulo-Vitor-dev)

---

## 📌 Sobre o desenvolvimento

Este projeto está sendo desenvolvido como parte do aprofundamento prático em **Desenvolvimento Full Stack, APIs, processamento de documentos e aplicações baseadas em Inteligência Artificial**.

Novas funcionalidades, testes e melhorias serão adicionados progressivamente ao repositório conforme a evolução do projeto.
