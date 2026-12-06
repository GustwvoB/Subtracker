# SubTracker

[![Status](https://img.shields.io/badge/status-em_produ%C3%A7%C3%A3o-brightgreen)]()
[![Versão](https://img.shields.io/badge/vers%C3%A3o-1.0.0-blue)]()
[![Python](https://img.shields.io/badge/python-3.12%2B-3776AB)]()
[![Django](https://img.shields.io/badge/django-6.1-092E20)]()
[![Licença](https://img.shields.io/badge/licen%C3%A7a-acad%C3%AAmica-lightgrey)]()

**Instituição:** Centro Universitário de Brasília (UniCEUB)<br>
**Curso:** Análise e Desenvolvimento de Sistemas<br>
**Disciplina:** Desenvolvimento Web<br>
**Turma / Semestre:** 4º Semestre, turma A<br>
**Professor(a):** Felippe Pires Ferreira<br>
**Status do projeto:** Publicado e em estabilização / documentação (`https://subtracker-lugf.onrender.com`)

---

## Sumário

- [1. Descrição do projeto](#1-descrição-do-projeto)
- [2. Funcionalidades](#2-funcionalidades)
- [3. Demonstração](#3-demonstração)
- [4. Tecnologias utilizadas](#4-tecnologias-utilizadas)
- [5. Arquitetura](#5-arquitetura)
- [6. Organização dos diretórios](#6-organização-dos-diretórios)
- [7. Participantes](#7-participantes)
- [8. Como executar](#8-como-executar)
- [9. Configuração](#9-configuração)
- [10. Testes](#10-testes)
- [11. Uso de inteligência artificial](#11-uso-de-inteligência-artificial)
- [12. Contribuição e fluxo de trabalho](#12-contribuição-e-fluxo-de-trabalho)
- [13. Histórico de versões](#13-histórico-de-versões)
- [14. Limitações e próximos passos](#14-limitações-e-próximos-passos)
- [15. Licença, referências e contato](#15-licença-referências-e-contato)

---

## 1. Descrição do projeto

O SubTracker é uma plataforma web criada para acabar com o descontrole e a bagunça no acompanhamento de assinaturas e despesas recorrentes. Hoje em dia, a maioria das pessoas ainda depende de checar extratos bancários manualmente ou de usar a própria memória para gerenciar serviços como streaming, ferramentas de trabalho, armazenamento em nuvem e licenças de software. O resultado disso costuma ser o mesmo: cobranças esquecidas, serviços acumulados sem uso e zero previsibilidade no orçamento do mês.

Para se destacar de aplicativos tradicionais do mercado (como Bobby ou Subscript), o SubTracker foca na solução de dois problemas muito comuns do dia a dia através de recursos práticos: a divisão proporcional de custos entre pessoas e a conversão automática de moedas em tempo real.

A divisão de custos permite cadastrar e gerenciar o valor de serviços compartilhados com familiares, amigos ou colegas de trabalho, como planos familiares de streaming, licenças em equipe ou até contas da casa. O usuário consegue enxergar com clareza o valor total do serviço e a fatia exata que cabe a cada participante, o que evita desentendimentos e facilita na hora de cobrar a parte de cada um.

Além disso, o sistema resolve a complicação das assinaturas internacionais com a conversão cambial dinâmica. Ao buscar cotações atualizadas por meio da integração com a AwesomeAPI (com consulta reserva na Frankfurter API, cache em banco de dados e cotação de contingência em caso de indisponibilidade ou limite de requisições), o SubTracker converte valores em moedas estrangeiras (como dólar e euro) para a moeda principal do usuário (BRL), com rateio mensal e divisão de custos exibidos no Dashboard e nos relatórios.

### Objetivos

- **Objetivo geral:** Desenvolver uma plataforma web centralizada para o gerenciamento inteligente de assinaturas e despesas recorrentes, permitindo o controle financeiro, a divisão de custos entre pessoas e a conversão automática de moedas estrangeiras.
- **Objetivos específicos:**
  - Permitir o cadastro, edição, consulta e cancelamento de assinaturas informando valor, ciclo de cobrança (mensal/anual), categoria e data de vencimento.
  - Oferecer a funcionalidade de divisão proporcional do custo de assinaturas compartilhadas entre múltiplos participantes/pessoas vinculadas.
  - Converter valores de assinaturas em moeda estrangeira (USD e EUR) para Reais (BRL) por meio de APIs de câmbio, cache persistente no banco de dados e mecanismo de contingência.
  - Apresentar um *Dashboard* e relatórios financeiros consolidados com métricas de gastos totais, impacto mensal, divisão por participante, distribuição por categoria e alertas visuais de próximos vencimentos.
  - Garantir a persistência e segurança dos dados dos usuários através de autenticação e controle de acesso individualizados.

### Público-alvo

- **Estudantes e Jovens Adultos:** Pessoas que dividem custos de assinaturas de streaming, música ou jogos com familiares, amigos ou colegas de república/apartamento.
- **Consumidores de Serviços Internacionais:** Usuários que assinam ferramentas digitais, plataformas digitais ou serviços em moeda estrangeira (dólar/euro) e precisam prever o custo real em Reais no seu orçamento diário.
- **Profissionais Autônomos e Freelancers:** Pessoas que gerenciam múltiplas assinaturas de softwares e ferramentas de produtividade para trabalho e precisam controlar seus gastos recorrentes.
- **Organizadores de Finanças Pessoais:** Qualquer pessoa que busca centralizar e organizar suas despesas recorrentes mensais/anuais para evitar cobranças indesejadas e surpresas no orçamento.

---

## 2. Funcionalidades

| Funcionalidade | Descrição | Status |
| --- | --- | --- |
| Autenticação de Usuários | Cadastro, login, controle de sessão e gerenciamento de perfil individual. | Planejada |
| Cadastro de Assinaturas | CRUD completo de assinaturas (nome, valor, moeda, categoria, ciclo de cobrança e data de vencimento). | Planejada |
| Divisão de Custos | Vinculação de pessoas/participantes por assinatura e cálculo do rateio do valor para cada um. | Planejada |
| Conversão de Moeda | Consumo de API externa de câmbio (AwesomeAPI) com *caching* em memória (`LocMemCache`) para conversão de moedas (USD/EUR para BRL). | Planejada |
| Busca e Filtros | Pesquisa dinâmica e filtragem de assinaturas por nome, categoria e status (ativa/pausada). | Planejada |
| Dashboard & Relatórios | Visão geral financeira com totalizadores mensais, gráficos de gastos por categoria e resumo exportável. | Planejada |
| API REST própria | Endpoints documentados para autenticação, gerenciamento e consulta de assinaturas e rateios. | Planejada |

### Requisitos não funcionais

| Funcionalidade | Descrição | Status |
| --- | --- | --- |
| Autenticação de Usuários | Cadastro, login, controle de sessão e gerenciamento de perfil individual. | Implementada |
| Cadastro de Assinaturas | CRUD completo de assinaturas (nome, valor, moeda, categoria, ciclo de cobrança e data de vencimento). | Implementada |
| Divisão de Custos | Vinculação de pessoas/participantes por assinatura e cálculo do rateio do valor para cada um. | Implementada |
| Conversão de Moeda | Consulta de câmbio (AwesomeAPI com fallback para Frankfurter API), cache via `DatabaseCache` no banco de dados e cotação de contingência (`5,50` USD / `6,00` EUR). | Implementada |
| Busca e Filtros | Pesquisa dinâmica e filtragem de assinaturas por nome, categoria e status. | Implementada |
| Dashboard & Relatórios | Visão geral financeira com totalizadores mensais, conversão para BRL, rateio por participante e distribuição por categoria. | Implementada |
| API REST própria | Endpoints com Django REST Framework e autenticação JWT para consulta e gestão de assinaturas e rateios. | Implementada |

### Requisitos não funcionais

- **Desempenho:** Utilização de `DatabaseCache` no banco de dados para reaproveitar cotações externas e evitar chamadas repetidas excessivas às APIs de câmbio.
- **Segurança:** Comunicação via HTTPS em produção no Render, `DEBUG=False`, `ALLOWED_HOSTS` configurado, senhas criptografadas no banco de dados (`PBKDF2/Django`) e segredos gerenciados via variáveis de ambiente.
- **Arquivos estáticos:** Servidos em produção com `WhiteNoise` e `collectstatic`.
- **Usabilidade:** Interface *web* responsiva com tema escuro e navegação intuitiva em *desktop* e dispositivos móveis.
- **Disponibilidade:** Aplicação publicada no Render em `https://subtracker-lugf.onrender.com` com banco PostgreSQL persistente.

---

## 3. Demonstração

- **URL em produção (Render):** <https://subtracker-lugf.onrender.com>
- **Painel administrativo Django:** <https://subtracker-lugf.onrender.com/admin/> (gerenciamento de categorias, usuários, assinaturas e divisões)
- **API REST — Documentação interativa (Swagger):** <https://subtracker-lugf.onrender.com/api/v1/docs/swagger/>
- **API REST — Exemplo de endpoint (Criar assinatura):** <https://subtracker-lugf.onrender.com/api/v1/docs/swagger/#/assinaturas/assinaturas_create>

---

## 4. Tecnologias utilizadas

| Camada | Tecnologia | Versão / Observação |
| --- | --- | --- |
| Linguagem | Python | 3.11+ |
| Backend | Django | 5.0+ |
| API REST | Django REST Framework + JWT | Autenticação por token JWT |
| Banco de dados | PostgreSQL (Produção via `dj-database-url`) / SQLite (Desenvolvimento) | 16+ |
| Cache | Django `DatabaseCache` | Tabela de cache persistida no banco |
| Arquivos estáticos | WhiteNoise | Servidos em produção após `collectstatic` |
| Frontend | Templates Django + HTML5, CSS3, JavaScript (Bootstrap 5) | - |
| Infraestrutura | Render (Web Service + PostgreSQL) + GitHub | Hospedagem em nuvem |

---

## 5. Arquitetura

O SubTracker utiliza uma arquitetura web centralizada em Django organizada por responsabilidade (`assinaturas`, `api`, configuração do projeto e templates/estáticos), com persistência em banco relacional e resiliência na consulta externa de câmbio.

```text
[Usuário / Navegador]
        │
        ▼
[Frontend: Django Templates + CSS/JS]
        │
        ▼
[Backend: Django Views + Django REST Framework (JWT)]
        │
        ├──> [Banco de Dados: PostgreSQL (Produção) / SQLite (Local)]
        │       └──> Inclui tabela de cache (DatabaseCache)
        │
        └──> [ExchangeRateService]
                ├──> 1. Cache no banco (DatabaseCache)
                ├──> 2. AwesomeAPI (principal)
                ├──> 3. Frankfurter API (reserva em caso de falha/429)
                └──> 4. Contingência (última cotação válida ou USD_DEFAULT / EUR_DEFAULT)
```

### Endpoints principais (API própria)
*Descritas no contrato inicial da API definido em `docs/api/`.*

| Método | Rota | Descrição |
| --- | --- | --- |
| `POST` | `/api/auth/register/` | Cadastro de novos usuários |
| `POST` | `/api/auth/login/` | Autenticação e geração de sessão/token |
| `GET` | `/api/subscriptions/` | Listar assinaturas do usuário autenticado (com busca e filtros) |
| `POST` | `/api/subscriptions/` | Criar nova assinatura |
| `GET` | `/api/subscriptions/{id}/` | Detalhar assinatura específica |
| `PUT` | `/api/subscriptions/{id}/` | Atualizar dados de uma assinatura |
| `DELETE` | `/api/subscriptions/{id}/` | Remover assinatura |
| `POST` | `/api/subscriptions/{id}/shares/` | Vincular pessoa e definir rateio/divisão de custo |
| `GET` | `/api/dashboard/summary/` | Retornar métricas financeiras consolidadas e cotações convertidas |

---

## 6. Organização dos diretórios

```text

├── docs/
│   ├── api/
│   │   └── contrato-api.md
│   ├── integracao-externa/
│   │   └── plano-integracao-externa.md
│   ├── modelagem/
│   │   ├── arquitetura/
│   │   │   └── .arquitetura.md
│   │   ├── banco-de-dados/
│   │   │   ├── diagrama-er.pdf
│   │   │   └── modelo-logico.pdf
│   │   ├── casos-de-uso/
│   │   │   └── especificacoes-casos-de-uso.pdf
│   │   └── classes/
│   │       └── diagrama-de-classes.pdf
│   ├── planejamento/
│   │   └── planejamento.md
│   ├── prototipos/
│   │   └── prototipos-identidade-visual.md
│   └── visao/
│       └── documento-de-visao.md
├── src/
│   └── subtracker/
│       ├── assinaturas/
│       ├── api/
│       ├── subtracker/
│       ├── static/
│       ├── templates/
│       └── manage.py
├── requirements.txt
└── README.md

```

---

## 7. Participantes

| Nome | Matrícula | Função no projeto |
| --- | --- | --- |
| Gustavo Barbosa | 22506610 | Liderança & Backend |
| Fred Gabriel | 22511576 | Frontend & UI/UX |
| Lucas de Jesus | 22504385 | Banco de Dados & Modelagem |
| Giovani Silva | 22503752 | Testes & Documentação |

**Professor(a) responsável:** Felippe Pires Ferreira

---

## 8. Como executar

### Execução local (desenvolvimento)

**1. Clone o repositório e acesse a pasta do projeto:**
```bash
git clone <URL_DO_REPOSITORIO>
cd <PASTA_DO_PROJETO>
```

**2. Crie e ative um ambiente virtual Python:**
```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate
```

**3. Instale as dependências:**
```bash
pip install -r requirements.txt
```

**4. Aplique as migrações e crie a tabela de cache no banco de dados:**
```bash
python src/subtracker/manage.py migrate
python src/subtracker/manage.py createcachetable
```

**5. Aplique as migrações e crie a tabela de cache no banco de dados:**
```bash
python src/subtracker/manage.py runserver
```

### Produção no Render

**Build Command:**
```bash
pip install -r requirements.txt && python src/subtracker/manage.py collectstatic --noinput && python src/subtracker/manage.py migrate && (python src/subtracker/manage.py createcachetable || true) && (python src/subtracker/manage.py createsuperuser --noinput || true)
```

**Start Command:**
```bash
gunicorn --chdir src/subtracker subtracker.wsgi:application
```

---

## 9. Configuração

| Variável | Obrigatória | Descrição | Exemplo |
| --- | --- | --- | --- |
| `SECRET_KEY` | Sim | Chave secreta de segurança do Django | `chave-secreta-producao` |
| `DEBUG` | Sim | Modo de depuração (`False` em produção) | `False` |
| `DATABASE_URL` | Sim | URL de conexão do banco de dados (`dj-database-url`) | `postgresql://usuario:senha@host:5432/banco` |
| `ALLOWED_HOSTS` | Sim | Domínios/hosts permitidos | `subtracker-lugf.onrender.com,localhost,127.0.0.1` |
| `USD_DEFAULT` | Não | Valor de contingência para Dólar (BRL) quando APIs falharem | `5.50` |
| `EUR_DEFAULT` | Não | Valor de contingência para Euro (BRL) quando APIs falharem | `6.00` |

---

## 10. Testes

A validação funcional da aplicação e da integração externa foi realizada manualmente nos fluxos de cadastro/login de usuários, cadastro e consulta de assinaturas em BRL e USD, divisão de custos, geração de relatórios, acesso ao Django Admin para cadastro de categorias e verificação de logs e fallback de câmbio no ambiente publicado no Render.

---

## 11. Uso de inteligência artificial

![Política de uso de IA — semáforo](images/semaforo.png)

### Declaração de uso

- **Houve uso de IA neste projeto?** Sim, a inteligência artificial foi utilizada como ferramenta de apoio e consultoria técnica durante o desenvolvimento, deploy, revisão de código e estruturação da documentação.
- **Ferramentas utilizadas:** Gemini e Claude.
- **Finalidade:** Apoio na configuração de deploy e variáveis de ambiente no Render, ajustes na resiliência da integração de câmbio e cache em banco, esclarecimento de dúvidas sobre Django e organização da documentação do projeto.
- **O que NÃO foi delegado à IA:** A concepção da ideia, a definição do problema, a regra de negócio do rateio de custos, o levantamento dos requisitos funcionais e não funcionais, a arquitetura do sistema, a modelagem de dados e a validação das entregas do grupo.

---

## 12. Contribuição e fluxo de trabalho

### Branches

- `main` — versão principal publicada e avaliada
- `feat/[nome]` — nova funcionalidade
- `fix/[nome]` — correção de defeito
- `docs/[nome]` — alterações só de documentação

### Commits

Uso de mensagens curtas e no imperativo:

- `feat: adiciona cadastro de reservas`
- `fix(assinaturas): adiciona API reserva e amplia pausa após falha de câmbio`
- `docs: atualiza README com estado de produção e arquitetura`

---

## 13. Histórico de versões

| Versão | Data | Descrição |
| --- | --- | --- |
| `0.1.0` | 03/10/2026 | Documentação inicial e especificação do projeto (Fase 1) |
| `1.0.0` | 06/12/2026 | Implementação completa, publicação no Render (https://subtracker-lugf.onrender.com), cache em banco, fallback de câmbio e atualização da documentação (Fase 2) |

---

## 14. Limitações e próximos passos

### Limitações Atuais
- **Plano gratuito no Render:** A instância gratuita pode adormecer após período de inatividade, tornando a primeira requisição após pausa mais lenta, e APIs externas gratuitas podem aplicar limite de requisições (429 Too Many Requests), cenário tratado por cache no banco, API reserva e cotação de contingência.
- **Conversão Simples de Moeda:** A conversão contempla apenas cotações diretas para Real (BRL), dependendo da disponibilidade da API externa (AwesomeAPI).

---

## 15. Licença, referências e contato

**Licença:** Uso exclusivamente acadêmico

### Documentação complementar

- **Índice da pasta `docs/`:** [`docs/README`](docs/README)
- **Casos de uso (diagrama + especificações):** [`docs/modelagem/casos-de-uso/especificacoes-casos-de-uso.pdf`](docs/modelagem/casos-de-uso/especificacoes-casos-de-uso.pdf)
- **Diagrama de classes:** [`docs/modelagem/classes/diagrama-de-classes.pdf`](docs/modelagem/classes/diagrama-de-classes.pdf)
- **Modelo conceitual (ER):** [`docs/modelagem/banco-de-dados/diagrama-er.pdf`](docs/modelagem/banco-de-dados/diagrama-er.pdf)
- **Modelo lógico:** [`docs/modelagem/banco-de-dados/modelo-logico.pdf`](docs/modelagem/banco-de-dados/modelo-logico.pdf)

### Referências

- **Django Software Foundation.** *Django documentation (v5.0).* Disponível em: <https://docs.djangoproject.com/>.
- **Django REST Framework.** *Django REST Framework documentation.* Disponível em: <https://www.django-rest-framework.org/>.
- **AwesomeAPI.** *API de Cotações de Moedas.* Disponível em: <https://docs.awesomeapi.com.br/api-de-moedas>.
- **Frankfurter API.** *Foreign exchange rates API.* Disponível em: <https://frankfurter.dev/>.
- **Bootstrap.** *Bootstrap v5.3 Documentation.* Disponível em: <https://getbootstrap.com/docs/5.3/>.

### Contato

Dúvidas sobre o projeto, envie um e-mail: gustavobs071@sempreceub.com

**Agradecimentos:** Ao corpo docente, aos monitores da disciplina e ao UniCEUB pelo suporte acadêmico e fornecimento dos materiais de estudo.
