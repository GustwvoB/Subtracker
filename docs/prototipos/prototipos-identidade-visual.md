# Protótipos e Identidade Visual

## 1. Nome do Projeto e Proposta Visual

- **Nome Oficial:** SubTracker.
- **Proposta Visual:** Dashboard Dark SaaS com estética limpa e funcional. A interface utiliza fundo escuro em grafite para reduzir fadiga visual, cartões de resumo com cantos arredondados e bordas sutis, botões de ação em índigo com destaque em turquesa e visualização clara de gastos, vencimentos, categorias e relatórios (com adaptação para impressão clara via `@media print`).
- **Ferramenta de Prototipagem:** Figma (com evolução visual consolidada na implementação em `subtracker.css` e templates Bootstrap 5).

## 2. Paleta de Coress

A paleta combina o **Índigo** (ações principais, foco e item ativo do menu) e o **Turquesa** (subtítulos, acentos e destaques visuais) sobre superfícies escuras em grafite, com cores semânticas para status e alertas.

| Aplicação / Função | Cor | Código / Variável CSS | Uso |
| --- | --- | --- | --- |
| Primária | Índigo | `#7C6CF0` (`--cor-primaria`) | Botões principais, foco e estado ativo; hover em `#6655E0` (`--cor-primaria-escura`) e realces em `#A296FA` (`--cor-primaria-clara`). |
| Acento / Destaque | Turquesa | `#2DD4BF` (`--cor-acento`) | Subtítulos em caixa alta, realces de links/ações e cor de destaque em `"Tracker"`. |
| Títulos / Cabeçalhos | Branco suave | `#F8FAFC` (`--cor-secundaria`) | Títulos (`h1`–`h6`), marca e textos em destaque. |
| Fundo principal | Grafite escuro | `#191C24` (`--cor-fundo`) | Fundo base da aplicação (`body`). |
| Cards, menu e navbar | Grafite médio | `#222631` (`--cor-superficie`) | Cards, barra lateral (`sidebar`), barra superior e rodapé. |
| Inputs e superfícies elevadas | Cinza ardósia escuro | `#2B303E` (`--cor-superficie-alta`) | Campos de formulário, hover de itens e ações secundárias. |
| Bordas | Cinza translúcido | `rgba(203, 213, 225, 0.14)` (`--cor-borda`) | Divisórias, contornos de cards, inputs e menus. |
| Texto principal | Cinza claro | `#E6EAF0` (`--cor-texto`) | Textos gerais e valores da interface. |
| Texto secundário / legendas | Cinza azulado | `#9CA6B8` (`--cor-texto-suave`) | Descrições, placeholders, subtítulos e metadados. |
| Alerta | Âmbar | `#F59E0B` (`--cor-alerta`) | Destaques de vencimentos próximos (`alerta-vencimento`). |
| Sucesso | Esmeralda | `#10B981` (`--cor-sucesso`) | Indicadores de status ativo e confirmações. |

*(Nota: na impressão/exportação do relatório via `@media print`, o estilo converte o fundo para branco `#FFFFFF` e os textos para tons escuros para facilitar a leitura impressa/PDF).*

## 3. Tipografia

Utilização do ecossistema gratuito Google Fonts, garantindo legibilidade em telas web e consistência tipográfica:

- **Fonte Primária (Títulos e Destaques):** `Poppins` (peso 600).
  - **Aplicação:** Títulos de páginas (`h1` a `h6`), marca na barra/menu e destaques estruturais.
- **Fonte Secundária (Texto de Corpo e Tabelas):** `Inter`.
  - **Aplicação:** Corpo da página, formulários, filtros, tabelas, métricas e descrições.

## 4. Logotipo e Assinatura Visual

- **Conceito da Marca:** Símbolo estilizado associado à gestão de assinaturas recorrentes acompanhado da assinatura tipográfica **SubTracker**, com `"Sub"` em tom claro e `"Tracker"` em turquesa (`#2DD4BF`).
- **Variantes de Aplicação:**
  1. **Principal (Barra Superior / Menu Lateral):** Símbolo gráfico + assinatura **SubTracker** exibida no topo das telas públicas e no menu lateral da área autenticada.
  2. **Monocromática / Impressão:** Adaptação de contraste para impressão e exportação de relatório em PDF (`@media print`).
  3. **Ícone / Favicon:** Versão reduzida do símbolo gráfico para identificação rápida na aba do navegador.

## 5. Mapeamento das Telas Implementadas e Protótipos

1. **Tela 1 — Autenticação (Login e Cadastro):**
   Cartão centralizado sobre fundo escuro com campos de e-mail e senha, botão de ação principal em índigo e acesso ao cadastro de nova conta.

2. **Tela 2 — Dashboard Principal (Visão Geral Financeira):**
   Resumo com gasto mensal e anual estimado (incluindo exibição de *"Sua parte"*), quantidade de assinaturas ativas, blocos de *"Vencem nos próximos 7 dias"* e *"Períodos de teste terminando"*, gráfico/barras de *"Gasto mensal por categoria"* e atalho para o relatório completo.

3. **Tela 3 — Gerenciamento de Assinaturas (Listagem, Busca e Filtros):**
   Listagem com busca por nome de serviço, filtros por categoria e vencimento, botão `"+ Nova assinatura"`, badges de status (como `Free trial`), exibição de moeda (`BRL`, `USD`, `EUR`), ciclo (`Mensal`, `Anual`), vencimento e ações (`Ver`, `Editar`, `Excluir`).

4. **Tela 4 — Formulário de Cadastro / Edição de Assinatura:**
   Formulário para criar ou editar assinaturas com serviço, categoria, valor, moeda, ciclo de cobrança, data de vencimento, opção de período de teste e divisão de custos com pessoas vinculadas.

5. **Tela 5 — Relatório de Gastos e Divisão de Custos:**
   Relatório com filtros por período e categoria, opção de impressão/PDF, resumo com total mensal, *"Sua parte"*, total de assinaturas e maior gasto, além do detalhamento por categoria com `TOTAL (R$)` e `SUA PARTE (R$)` e gerenciamento da divisão de custos das assinaturas.

## 6. Protótipo

**Link do Protótipo criado no Figma:** https://skip-sienna-80020486.figma.site/
