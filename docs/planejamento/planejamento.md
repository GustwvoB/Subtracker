# Planejamento

## 1. Integrantes e Responsabilidades (por Camada Técnica)

| Integrante | Camada Técnica / Responsabilidade | Principais Entregáveis |
| --- | --- | --- |
| Gustavo Barbosa | Liderança & Backend | Arquitetura Django, modelos de dados, integração de câmbio (`ExchangeRateService`), API REST e deploy no Render. |
| Fred Gabriel | Frontend & UI/UX | Templates HTML5/Bootstrap 5, responsividade, identidade visual das telas e integração com as views do Django. |
| Lucas de Jesus | Banco de Dados & Modelagem | Modelagem relacional, PostgreSQL/`DatabaseCache`, migrações e consistência dos dados. |
| Giovani Silva | Testes, Segurança & Documentação | Documentação do projeto, evidências e relatórios de análise estática/dinâmica (SAST/DAST) e apoio à validação. |

## 2. Cronograma e Marcos (Milestones)

- **Fase 1 (Especificação e Documentação):** 05/10/2026
- **Fase 2 (Desenvolvimento e Entrega Final):** 30/11/2026

```
[05/10] Fase 1 ──> [Sprint 1: Core & Models] ──> [Sprint 2: Views & Templates] ──> [Sprint 3: API REST & Rateio] ──> [Sprint 4: Security & Deploy] ──> [30/11] Entrega Final
```

| Marco / Milestone | Período / Data Limite | Foco de Entrega |
| --- | --- | --- |
| Marco 1: Setup & Core Data | 06/10 a 19/10/2026 | Repositório estruturado, Django configurado, Models criados e banco PostgreSQL ativo. |
| Marco 2: Interface & CRUDs | 20/10 a 02/11/2026 | Interface web funcional (Dashboard, telas de listagem, cadastro e autenticação). |
| Marco 3: API REST & Regras Avançadas | 03/11 a 16/11/2026 | Endpoints DRF, regras automáticas de rateio de custos e integração com AwesomeAPI. |
| Marco 4: Segurança, Deploy & QA | 17/11 a 27/11/2026 | Suíte de testes aprovada, varredura SAST/DAST concluída e deploy ativo no Render. |
| Marco Final: Apresentação | 28/11 a 30/11/2026 | Validação do checklist final e preparação do material de apresentação. |

## 3. Backlog / Lista de Tarefas (Fase 2)

1. **Configuração Inicial:** setup do projeto Django, arquivo `.env` e conexão ao PostgreSQL.
2. **Modelagem de Dados:** criação das entidades `Usuario`, `Categoria`, `Assinatura`, `PessoaVinculada` e `DivisaoAssinatura` com migrações.
3. **Autenticação de Usuários:** fluxos de registro, login, logout e controle de acesso.
4. **CRUD de Assinaturas:** formulários e telas de gestão de assinaturas recorrentes.
5. **Integração Câmbio (`ExchangeRateService`):** serviço de consulta com `DatabaseCache` (1 hora), AwesomeAPI, Frankfurter API de reserva, pausa de 300s após falha e contingência (`USD_DEFAULT`/`EUR_DEFAULT`).
6. **Módulo de Rateio de Custos:** funcionalidade de vinculação de pessoas e cálculo automatizado de frações de custo.
7. **Dashboard Financeiro:** totais consolidados, conversão visual BRL e alertas de vencimento.
8. **API REST própria:** serializadores, autenticação JWT/Bearer e documentação interativa.
9. **Segurança (SAST/DAST):** execução das análises estática e dinâmica, interpretação dos achados, correções e elaboração do relatório de segurança.
10. **Deploy & Entrega Final:** implantação no Render com HTTPS, `DEBUG=False`, variáveis de ambiente configuradas, revisão da documentação e publicação da tag final.

### Ambiente publicado

- **Aplicação web:** https://subtracker-lugf.onrender.com
- **Admin Django:** https://subtracker-lugf.onrender.com/admin
- **Documentação da API:** https://subtracker-lugf.onrender.com/api/v1/docs/swagger/

## 4. Estratégia de Execução e Comunicação

- **Metodologia:** Kanban adaptado através do GitHub Projects, com colunas `Backlog`, `In Progress`, `Review/PR` e `Done`.
- **controle de Código (Git):** padrão GitFlow simples com branch `main` protegida, desenvolvimento em branches por funcionalidade (`feat/...`) e necessidade de pelo menos 1 aprovação via Pull Request.

## 5. Matriz de Gestão de Riscos

| Risco Mapeado | Impacto | Mitigação / Plano de Ação | Responsável pelo Monitoramento |
| --- | --- | --- | --- |
| Indisponibilidade ou rate limit (`429`) da API de Cotação | Alto | Uso de `DatabaseCache`, Frankfurter API de reserva, pausa de 300s após falha e contingência (`USD_DEFAULT`/`EUR_DEFAULT`). | Gustavo Barbosa |
| Atrasos na Integração Frontend/Backend | Médio | Contrato de API definido na Fase 1 e alinhamento contínuo entre telas e endpoints. | Fred Gabriel |
| Atraso no Deploy / Instabilidade no Render | Médio | Configuração antecipada no Render com `gunicorn`, `WhiteNoise`, PostgreSQL e variáveis de ambiente. | Lucas de Jesus |
| Conflitos de Versão ou Falhas de Segurança | Médio | Branches isoladas, Pull Requests, revisão documental e análises SAST/DAST com correções priorizadas. | Giovani Silva |
