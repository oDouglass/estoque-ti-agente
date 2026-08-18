# 🤖 Estoque TI Agente

Agente inteligente desenvolvido para o **Challenge Alura Agentes**.

O projeto utiliza uma base de conhecimento composta por documentos PDF e um arquivo CSV de inventário para responder perguntas em linguagem natural sobre o ambiente de Estoque de TI.

---

## 🎯 Objetivo

Criar um agente capaz de consultar informações de documentos e dados de inventário utilizando uma arquitetura **RAG (Retrieval-Augmented Generation)**.

O agente pode responder perguntas relacionadas a:

- Políticas do estoque;
- Procedimentos de solicitação e entrega;
- Empréstimo e devolução de equipamentos;
- Manutenção e incidentes;
- Perguntas frequentes;
- Equipamentos disponíveis no inventário.

---

## 🧠 Arquitetura

```text
PDFs + CSV
    ↓
Processamento dos documentos
    ↓
Divisão em chunks
    ↓
Embeddings Gemini
    ↓
FAISS
    ↓
Busca semântica
    ↓
Contexto relevante
    ↓
Google Gemini
    ↓
Resposta do agente
```

A aplicação possui uma interface desenvolvida com **Streamlit**.

---

## 🛠️ Tecnologias utilizadas

- Python
- Streamlit
- Google Gemini
- LangChain
- FAISS
- PyPDF
- Pandas

### Modelos utilizados

- **LLM:** `gemini-3.1-flash-lite`
- **Embeddings:** `models/gemini-embedding-001`

---

## 📚 Base de conhecimento

A aplicação utiliza os seguintes documentos:

### PDFs

- `01_politica_estoque_ti.pdf`
- `02_procedimento_solicitacao_entrega.pdf`
- `03_emprestimo_devolucao_equipamentos.pdf`
- `04_manutencao_incidentes_equipamentos.pdf`
- `05_faq_estoque_ti.pdf`

### Inventário

- `06_inventario_ti.csv`

O inventário contém informações como:

- Patrimônio;
- Tipo;
- Modelo;
- Status;
- Localização;
- Responsável.

---

## 📂 Estrutura do projeto

```text
estoque-ti-agente/
│
├── app/
│   ├── config.py
│   ├── document_loader.py
│   ├── main.py
│   └── rag.py
│
├── data/
│   └── documents/
│       ├── 01_politica_estoque_ti.pdf
│       ├── 02_procedimento_solicitacao_entrega.pdf
│       ├── 03_emprestimo_devolucao_equipamentos.pdf
│       ├── 04_manutencao_incidentes_equipamentos.pdf
│       ├── 05_faq_estoque_ti.pdf
│       └── 06_inventario_ti.csv
│
├── test_documents.py
├── test_gemini.py
├── test_rag.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# 🚀 Como executar

## 1. Clonar o repositório

```bash
git clone https://github.com/oDouglass/estoque-ti-agente.git
cd estoque-ti-agente
```

## 2. Criar o ambiente virtual

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

## 4. Configurar a API do Gemini

Crie um arquivo `.env` na raiz do projeto:

```env
GEMINI_API_KEY=SUA_CHAVE_AQUI
```

O arquivo `.env` está protegido pelo `.gitignore`.

## 5. Executar a aplicação

```bash
streamlit run app/main.py
```

---

# 💬 Exemplos de perguntas

Alguns exemplos de perguntas que podem ser feitas ao agente:

> Existe algum notebook disponível no estoque?

> Qual é o procedimento para solicitar um equipamento?

> Como funciona o empréstimo e a devolução de equipamentos?

> Quais equipamentos estão disponíveis?

> O que fazer em caso de equipamento com defeito?

---

# 🖥️ Aplicação funcionando

A aplicação foi executada e testada localmente utilizando a interface do Streamlit.

### Tela da aplicação

![Aplicação funcionando](docs/images/aplicacao.png)

### Exemplo de pergunta e resposta

![Pergunta e resposta](docs/images/pergunta-resposta.png)

---

# ☁️ Deploy na Oracle Cloud Infrastructure

Como parte do Challenge, foi realizada a preparação da infraestrutura para implantação do projeto na **Oracle Cloud Infrastructure (OCI)**.

## Infraestrutura criada

Foi criada uma instância Always Free utilizando a shape:

```text
VM.Standard.E2.1.Micro
```

Configuração:

```text
1 OCPU
1 GB de memória
Oracle Linux 9
```

Também foram configurados:

- Região: **Brazil East (São Paulo)**
- Virtual Cloud Network (VCN)
- Subnet pública
- Internet Gateway
- Endereço IP público
- Acesso SSH

### Infraestrutura de rede

**VCN:**

```text
estoque-ti-vcn
```

**Subnet:**

```text
public-subnet-estoque-ti-vcn
```

---

## 🔐 Acesso SSH

O acesso à instância foi realizado com sucesso através de SSH.

Após a conexão, foi possível acessar o terminal da instância:

```text
[opc@estoque-ti-agente ~]$
```

![Acesso SSH na OCI](docs/images/oci-ssh.png)

---

## ⚠️ Limitação de recursos da instância AMD

Embora a instância AMD tenha sido criada e o acesso SSH tenha funcionado, a configuração de **1 GB de RAM** mostrou-se insuficiente para executar o ambiente completo da aplicação.

Durante a preparação do ambiente, até mesmo a instalação de pacotes do sistema apresentou encerramento por falta de memória.

Ao tentar instalar o Git através do `dnf`, o processo foi encerrado pelo mecanismo OOM (Out Of Memory) do Linux.

O sistema registrou:

```text
oom-kill
task=dnf
Out of memory: Killed process
```

![Erro de falta de memória](docs/images/oci-oom.png)

Dessa forma, a instância AMD foi utilizada para validar:

- Infraestrutura da OCI;
- Acesso SSH;
- Sistema operacional;
- Conectividade;
- Ambiente de execução.

Porém, **não foi possível executar o agente RAG completo nessa máquina devido à limitação de memória**.

---

# 🔄 Tentativa de utilizar uma instância com mais memória

Para executar o projeto adequadamente, foi realizada uma tentativa de criação de uma instância:

```text
Shape:
VM.Standard.A1.Flex

OCPU:
1

Memória:
6 GB
```

Essa configuração está dentro dos limites Always Free disponíveis na conta:

```text
2 OCPUs
12 GB de memória
```

A configuração de 1 OCPU e 6 GB foi escolhida por oferecer memória suficiente para executar o ambiente Python, as dependências do projeto e a aplicação Streamlit.

---

## ❌ Erro de capacidade

A OCI não permitiu a criação da instância e apresentou o seguinte erro:

```text
Out of capacity for shape VM.Standard.A1.Flex
```

![Erro de capacidade da OCI](docs/images/oci-out-of-capacity.png)

A tentativa também foi realizada com uma configuração ainda menor, utilizando:

```text
1 OCPU
1 GB de memória
```

Mesmo assim, a OCI continuou retornando o erro de falta de capacidade.

---

# 🔎 Verificação através da OCI CLI

Para confirmar se o problema estava relacionado à configuração da conta ou à capacidade física da OCI, foi utilizado o **Compute Capacity Report** através da OCI CLI.

A conta possuía os seguintes limites Always Free para a família A1:

```text
2 OCPUs
12 GB de memória
```

A capacidade física foi então consultada para:

```text
Availability Domain:
AD-1

Shape:
VM.Standard.A1.Flex

OCPU:
1

Memória:
6 GB
```

A OCI retornou:

```text
availability-status:
OUT_OF_HOST_CAPACITY
```

![OCI Capacity Report](docs/images/oci-capacity-repor.png)

O resultado confirma que **não havia capacidade física disponível para provisionar uma nova instância A1 na região Brazil East (São Paulo)** no momento da tentativa.

Portanto, o problema não estava relacionado à falta de cota da conta ou à configuração escolhida, mas à disponibilidade de infraestrutura física da OCI para essa shape na região.

---

# 📌 Resultado do processo de deploy

O processo de implantação chegou até a etapa de infraestrutura e acesso à OCI:

```text
Projeto desenvolvido
        ↓
Aplicação testada localmente
        ↓
VCN criada
        ↓
Subnet pública criada
        ↓
Internet Gateway criado
        ↓
Instância AMD criada
        ↓
Acesso SSH realizado
        ↓
1 GB RAM insuficiente para o projeto
        ↓
Tentativa de A1.Flex
        ↓
1 OCPU + 6 GB
        ↓
OUT_OF_HOST_CAPACITY
```

## Status

| Etapa | Status |
|---|---|
| Desenvolvimento do agente | ✅ Concluído |
| Processamento dos PDFs | ✅ Concluído |
| Processamento do CSV | ✅ Concluído |
| Embeddings | ✅ Concluído |
| FAISS | ✅ Concluído |
| RAG | ✅ Concluído |
| Interface Streamlit | ✅ Concluída |
| Testes locais | ✅ Realizados |
| VCN na OCI | ✅ Criada |
| Subnet pública | ✅ Criada |
| Internet Gateway | ✅ Criado |
| Instância AMD | ✅ Criada |
| Acesso SSH | ✅ Realizado |
| Execução do agente na AMD | ❌ Memória insuficiente |
| Instância A1 — 1 OCPU / 6 GB | ❌ Indisponível |
| Deploy final na OCI | ⚠️ Bloqueado por falta de capacidade |

---

# 🧪 Testes

O projeto possui scripts para validação dos principais componentes.

### Teste de carregamento dos documentos

```bash
python test_documents.py
```

### Teste da conexão com o Gemini

```bash
python test_gemini.py
```

### Teste do RAG

```bash
python test_rag.py
```

---

# 🎓 Challenge Alura Agentes

Projeto desenvolvido como parte do **Challenge Alura Agentes**, com foco na construção de um agente inteligente utilizando documentos como fonte de conhecimento e arquitetura RAG.

A aplicação foi desenvolvida e validada localmente.

A infraestrutura OCI também foi preparada e testada, incluindo rede, instância, acesso SSH e validação da capacidade de provisionamento.

O deploy final não pôde ser concluído devido à indisponibilidade de capacidade da `VM.Standard.A1.Flex` na região **Brazil East (São Paulo)** durante o período do Challenge.

---

## 👨‍💻 Autor

**Douglas Gavazzoni**

Projeto desenvolvido para fins educacionais.