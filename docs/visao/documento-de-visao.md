# Documento de Visão — SubTracker

## 1. Contexto e Problema

Hoje em dia a gente vive cercado de assinatura. É streaming, nuvem, academia, aplicativo de trabalho... Quando você vai ver, tem dezenas de cobranças caindo todo mês no cartão no automático e você nem percebe.
Além disso, é super comum o pessoal dividir plano familiar ou custos de moradia entre amigos e colegas de quarto. A real necessidade do SubTracker aparece exatamente quando a fatura chega no fim do mês.
Uma lista gigante de pequenos débitos automáticos picados em várias datas e moedas diferentes, deixando qualquer um perdido sem saber pra onde o dinheiro está indo.

Percebemos que o problema principal não é só o valor total da conta, mas sim a bagunça na hora de acompanhar esses gastos. Na prática, o usuário esbarra em quatro dificuldades principais:

- **Esquecimento e renovações indesejadas:** o usuário assina um período de teste (free trial) ou um serviço temporário, esquece de cancelar a tempo e é cobrado automaticamente.
- **Acúmulo de cobranças invisíveis:** várias assinaturas pequenas de R$ 15 a R$ 40 que, somadas, pesam o orçamento mensal sem que a pessoa perceba.
- **Falta de controle na divisão de contas:** dificuldade e atrito na hora de lembrar e cobrar quem divide o plano familiar (ex: ter que cobrar R$ 10 todo mês dos amigos).
- **Oscilação de câmbio em serviços internacionais:** cobranças em dólares ou euros (como plataformas de dev, jogos ou ferramentas de IA) que pegam o usuário de surpresa na fatura por causa da variação do câmbio e das taxas de IOF.

## 2. Justificativa

Vale a pena resolver esse problema porque ele afeta diretamente a saúde financeira e a organização pessoal dos usuários. Sem uma ferramenta dedicada como o SubTracker, o custo é sempre ser pego de surpresa no fim do mês: as pessoas continuam pagando por serviços que não utilizam mais simplesmente porque esqueceram da existência deles ou perderam o dia exato da renovação. Além disso, o usuário perde tempo tentando controlar isso em planilhas manuais e ultrapassadas que rapidamente ficam desatualizadas. O SubTracker surge para centralizar, automatizar alertas visuais de vencimento, calcular gastos futuros acumulados e garantir que o usuário retome o controle total sobre suas finanças recorrentes de forma simples e intuitiva.

## 3. Objetivos

### Objetivo Geral

Desenvolver uma aplicação web para centralizar, gerenciar e dar visibilidade aos gastos com assinaturas e serviços recorrentes, permitindo que o usuário controle prazos, valores e divisões de custos em um só lugar.

### Objetivos Específicos

- **Gestão Centralizada de Assinaturas:** permitir o cadastro, edição e cancelamento (CRUD) de serviços recorrentes, registrando dados como valor, ciclo de cobrança (mensal/anual), categoria e data de vencimento.
- **Alertas Visuais no Dashboard** *(dor: esquecimento)*: exibir alertas destacados no painel principal indicando assinaturas com vencimento nos próximos dias e períodos de teste (free trial) prestes a expirar.
- **Visão Geral e Totalizadores** *(dor: acúmulo invisível)*: Uma tela principal que mostra o gasto mensal e anual em um só lugar, permitindo enxergar exatamente para onde o dinheiro está indo.
- **Divisão de Custos com Terceiros** *(dor: divisão de contas)*: permitir o vínculo de outras pessoas a uma assinatura cadastrada, calculando automaticamente a parte de cada um para facilitar o controle de pagamentos compartilhados.
- **Suporte a Múltiplas Moedas** *(dor: oscilação de câmbio)*: permitir o cadastro de assinaturas internacionais em moedas estrangeiras (`USD` e `EUR`), buscando cotações com cache no banco (`DatabaseCache`), AwesomeAPI, Frankfurter API de reserva e contingência quando necessário para exibir valores estimados em `BRL` sem quebrar a tela.

## 4. Público-Alvo

- **Estudantes e Jovens Adultos:** pessoas que utilizam vários serviços digitais (streaming, estudos, ferramentas) e compartilham assinaturas familiares e despesas de moradia com amigos.
- **Profissionais e Freelancers:** usuários que mantêm assinaturas de softwares e ferramentas de trabalho recorrentes (SaaS, armazenamento em nuvem, ferramentas de IA).

## 5. Stakeholders

- **Equipe de Desenvolvimento (Grupo do Projeto):** responsável por planejar, projetar, codificar e testar a aplicação web, incluindo as tarefas de administração e manutenção da plataforma.
- **Professor/Avaliador:** responsável por orientar, avaliar os entregáveis acadêmicos, a arquitetura da aplicação e o cumprimento do escopo do projeto.

## 6. Escopo

### Dentro do Escopo

- **Autenticação e Gestão de Usuários:** cadastro, login, logout e gerenciamento de perfil do usuário.
- **Gestão de Assinaturas (CRUD Completo):** cadastro, visualização, edição e exclusão de assinaturas e gastos recorrentes (nome, valor, moeda, ciclo de cobrança, categoria, data de vencimento e status).
- **Dashboard Financeiro e Alertas Visuais:** painel principal apresentando o valor total consolidado dos gastos (mensal/anual), total por categoria e destaques visuais para renovações próximas e prazos de teste (free trial) a vencer.
- **Divisão Simples de Custos:** funcionalidade para vincular nome/e-mail de terceiros à assinatura e calcular a parte individualmente de cada pessoa (controle apenas informativo de quem divide a conta).
- **Conversão Estimada de Câmbio:** suporte ao cadastro em moeda estrangeira (`USD` e `EUR`), utilizando serviço de câmbio com `DatabaseCache` (1 hora), AwesomeAPI, Frankfurter API como reserva, pausa de 300s após falha e contingência (`USD_DEFAULT` e `EUR_DEFAULT` / última cotação válida) para obter o valor atual aproximado em `BRL` na visualização, sem histórico.
- **Busca, Filtros e Relatório:** consulta de assinaturas por nome, categoria ou vencimento, além da geração, visualização e impressão/exportação em PDF do relatório de gastos.
- **API REST Própria:** endpoints REST para consulta e consumo dos dados das assinaturas e totais.

### Fora do Escopo

- **Processamento de Pagamentos e Gateway:** não haverá integração com sistemas financeiros (PagSeguro, Mercado Pago, PIX) para realizar pagamentos ou transferências reais entre usuários.
- **Envio Automático de E-mails/Push Notifications:** não haverá disparo externo de mensagens (os alertas de vencimento serão estritamente visuais na tela do dashboard).
- **Leitura Automática de Faturas/Open Finance:** não haverá importação automática de dados via leitura de e-mails, PDF de faturas ou APIs bancárias.
- **Histórico/Gráfico de Variação Cambial:** não haverá histórico ou gráfico de oscilação de moedas ao longo do tempo. Apenas a cotação estimada no momento da consulta.
- **Aplicativo Mobile Nativo:** a aplicação será exclusivamente responsiva (acessível via navegadores em desktops e dispositivos móveis).
- **Múltiplos Workspaces/Organizações:** a plataforma será focada na gestão individual do usuário e seus vínculos diretos de divisão de contas, sem separação por empresas ou equipes independentes.

## 7. Restrições

- **Tecnológicas:**
  - Desenvolvimento obrigatório utilizando Python com o framework Django e Django REST Framework (DRF) para a API REST própria.
  - Utilização de banco de dados relacional (SQLite para ambiente de desenvolvimento local e PostgreSQL para produção/hospedagem).
  - Uso de serviços de hospedagem web gratuitos (como Render ou Railway) para deploy do projeto sem custos financeiros adicionais para o grupo.
- **De Prazo e Regras:**
  - Prazos de entrega fixos e não negociáveis estabelecidos pelo calendário acadêmico para as entregas da Fase 1 (Documentação/Arquitetura) e Fase 2 (Implementação/Deploy/Apresentação).
- **De Equipe:**
  - Disponibilidade de desenvolvimento limitada à carga horária e horários livres dos integrantes do grupo ao longo do semestre letivo.
- **Acadêmicas/Institucionais:**
  - Repositório deve seguir o template oficial fornecido pelo professor, documentação deve ser versionada publicamente no GitHub, segredos e credenciais não podem ser versionados (devem ser fornecidos via variáveis de ambiente).

## 8. Ambiente de Produção

- **Aplicação web:** https://subtracker-lugf.onrender.com
- **Painel administrativo Django:** https://subtracker-lugf.onrender.com/admin
- **Documentação da API REST:** https://subtracker-lugf.onrender.com/api/v1/docs/swagger/
- **Regra de segurança:** credenciais administrativas, chaves, tokens e arquivos `.env` não devem ser armazenados neste repositório.

## 9. Premissas

- **Disponibilidade da API Externa:** assume-se que as APIs públicas de cotação de moedas (como AwesomeAPI e Frankfurter API) permanecerão acessíveis via HTTPS durante o uso e a apresentação do projeto, com mecanismos locais de cache e contingência caso ocorram falhas ou limites de requisição.
- **Acesso do Usuário:** assume-se que os usuários finais possuem conexão com a internet e utilizam navegadores web modernos com suporte a JavaScript (Google Chrome, Firefox, Edge, Safari).
- **Dados Fictícios de Teste:** assume-se que os dados cadastrados na aplicação durante os testes e demonstrações serão fictícios ou inseridos manualmente pelos próprios usuários para fins de avaliação.

## 10. Riscos Iniciais e Ações de Mitigação

1. **Risco Técnico — Indisponibilidade ou rate limit (`429`) da API externa de câmbio**
  - *Impacto:* lentidão, bloqueio temporário por excesso de requisições ou falha ao converter assinaturas em `USD` e `EUR`.
  - *Mitigação:* utilizar `DatabaseCache` no banco de dados, fallback para a Frankfurter API, pausa controlada de 300s após falha e contingência (`USD_DEFAULT` / `EUR_DEFAULT` ou última cotação válida) para manter a página funcionando sem erro `500`.
2. **Risco de Escopo — Aumento indevido do escopo (Scope Creep)**
  - *Impacto:* tentativa de adicionar funcionalidades complexas (ex.: envio de e-mails, gráficos temporais) comprometendo o prazo de entrega.
  - *Mitigação:* manter rigorosamente os limites definidos na seção "Fora do Escopo" e registrar ideias extras apenas na seção de melhorias futuras (Roadmap).
3. **Risco de Equipe — Desalinhamento na divisão de tarefas ou atraso em entregas individuais**
  - *Impacto:* acúmulo de tarefas na reta final das entregas das fases do projeto.
  - *Mitigação:* realizar reuniões de alinhamento, utilizar um quadro Kanban (como GitHub Projects) para acompanhamento das tarefas e revisar documentação, deploy e segurança antes da entrega final.

## 11. Critérios de Sucesso

### Critérios Acadêmicos e Técnicos

- **Deploy e Acessibilidade:** aplicação web publicada no Render e acessível publicamente via HTTPS (`https://subtracker-lugf.onrender.com`) com `DEBUG=False`, `WhiteNoise` e PostgreSQL até o encerramento da avaliação.
- **API REST Própria:** endpoints REST próprios (Django REST Framework com autenticação JWT e documentação Swagger) respondendo às requisições com os códigos de status HTTP adequados (ex.: `200 OK`, `201 Created`, `204 No Content`, `400 Bad Request`, `401 Unauthorized`, `404 Not Found`).
- **Consumo de API Externa e Resiliência:** integração funcional com cotações de `USD` e `EUR` para `BRL`, utilizando `DatabaseCache`, AwesomeAPI, Frankfurter API de reserva, pausa de 300s após falha e contingência para evitar a queda da aplicação.
- **Análise de Segurança (SAST/DAST):** execução e documentação das etapas de análise estática e dinâmica de segurança no repositório conforme exigido na especificação do projeto.
- **Qualidade de Código e Repositório:** repositório no GitHub estruturado segundo o template fornecido, sem exposição de credenciais, segredos, tokens ou `.env`.

### Critérios Funcionais e de Produto

- **Fluxo de Gestão de Assinaturas (CRUD Completo):** usuário consegue cadastrar, visualizar, editar, filtrar e excluir uma assinatura, com as mudanças refletidas imediatamente na interface.
- **Consolidação Financeira no Dashboard:** cálculo automático e correto do valor total gasto no mês e no ano (e respectiva parte do usuário) no painel principal, incluindo o somatório por categoria.
- **Visibilidade de Vencimentos e Testes:** destaque visual claro no dashboard para assinaturas com vencimento nos próximos 7 dias e alertas para períodos de teste (`free trial`) prestes a expirar.
- **Divisão Transparente de Custos:** ao vincular terceiros a uma assinatura, a plataforma calcula e exibe a parte individual de cada participante.
- **Relatório Demonstrativo:** geração, visualização e impressão/exportação em PDF de relatório de gastos com filtros por categoria ou período.
