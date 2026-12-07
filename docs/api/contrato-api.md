# Contrato da API — Ambiente de Produção

## 1. Visão Geral e Diretrizes de Design

- **URL da aplicação:** `https://subtracker-lugf.onrender.com`
- **Base URL da API:** `https://subtracker-lugf.onrender.com/api/v1/`
- **Documentação interativa:** `https://subtracker-lugf.onrender.com/api/v1/docs/swagger/`
- **Schema OpenAPI:** `https://subtracker-lugf.onrender.com/api/v1/schema/`
- **Formato de Dados:** JSON (`application/json`)
- **Mecanismo de Autenticação:** JWT (JSON Web Token) via `Authorization: Bearer <access_token>`. O token é obtido em `/api/v1/auth/token/` e renovado em `/api/v1/auth/token/refresh/`.
- **Padrão de Serialização de Relacionamentos (DRF):**
  - **Leitura (`GET`):** relacionamentos (ex: `categoria`) são expandidos como objetos estruturados para facilitar o consumo pelo cliente frontend sem necessidade de requisições adicionais.
  - **Escrita (`POST`/`PUT`):** os relacionamentos aceitam apenas o ID da chave primária (ex: `id_categoria: 1`).
- **Cálculo de Cota-Parte:** o campo `percentual_cota` da divisão de custos é calculado automaticamente pelo backend (100 ÷ número de pessoas vinculadas à assinatura, incluindo o próprio usuário dono), sendo recalculado a cada inclusão ou remoção de participante. Não é um campo aceito em requisições de escrita.
- **Tratamento de Segurança:** tentativas de acesso a recursos de outros usuários retornam código `404 Not Found` em vez de `403 Forbidden`, para evitar confusão de dados.
- **Padrão de Respostas de Erro:**
  ```json
  { "detail": "Mensagem explicativa do erro ou campos inválidos." }
  ```
- **Conversão Cambial e Contingência:** valores em moedas estrangeiras (`USD` e `EUR`) são convertidos para `BRL` no backend via serviço de câmbio com `DatabaseCache`, AwesomeAPI, Frankfurter API (reserva) e cotação de contingência quando necessário.

## 2. Tabela Resumo dos Endpoints Expostos

| Recurso | Método HTTP | Endpoint | Descrição / Caso de Uso Relacionado | Autenticação |
| --- | --- | --- | --- | --- |
| Autenticação | POST | `/api/v1/auth/token/` | Autentica o usuário e retorna os tokens `access` e `refresh`. | Nenhuma |
| Autenticação | POST | `/api/v1/auth/token/refresh/` | Renova o token de acesso usando o token `refresh`. | Nenhuma |
| Assinaturas | GET | `/api/v1/assinaturas/` | Lista as assinaturas do utilizador (busca, paginação e filtros por categoria/moeda). | JWT |
| Assinaturas | POST | `/api/v1/assinaturas/` | Cadastra uma nova assinatura (UC04). | JWT |
| Assinaturas | GET | `/api/v1/assinaturas/{id}/` | Detalha uma assinatura específica com objetos expandidos. | JWT |
| Assinaturas | PUT | `/api/v1/assinaturas/{id}/` | Atualiza uma assinatura existente (UC05). | JWT |
| Assinaturas | DELETE | `/api/v1/assinaturas/{id}/` | Remove uma assinatura do sistema via exclusão física (UC06). | JWT |
| Divisão de Custos | POST | `/api/v1/assinaturas/{id}/divisoes/` | Vincula uma pessoa cadastrada à assinatura; cota-parte calculada automaticamente (UC09). | JWT |
| Divisão de Custos | DELETE | `/api/v1/assinaturas/{id}/divisoes/{id_divisao}/` | Remove o vínculo de divisão de custos entre uma pessoa e a assinatura (UC09). | JWT |
| Categorias | GET | `/api/v1/categorias/` | Lista as categorias disponíveis no sistema. | JWT |
| Pessoas Vinculadas | GET | `/api/v1/pessoas-vinculadas/` | Lista os contatos/pessoas vinculadas criados pelo utilizador. | JWT |
| Pessoas Vinculadas | POST | `/api/v1/pessoas-vinculadas/` | Cadastra uma nova pessoa vinculada à conta do utilizador. | JWT |
| Dashboard / Totais | GET | `/api/v1/dashboard/resumo/` | Retorna os indicadores consolidados de gastos do utilizador (UC08). | JWT |

## 3. Detalhamento dos Endpoints e Exemplos JSON

### 3.1. Autenticação — Obtenção e Renovação de Token JWT

- **Endpoint:** `POST /api/v1/auth/token/` (renovação em `POST /api/v1/auth/token/refresh/`)
- **Autenticação:** Nenhuma (Pública).

**Requisição**
```json
{
  "username": "gustavo@email.com",
  "password": "<senha_do_usuario>"
}
```

**Resposta de Sucesso (`200 OK`)**
```json
{
  "access": "<jwt_access_token>",
  "refresh": "<jwt_refresh_token>"
}
```

### 3.2. Listar Assinaturas (Leitura com Objetos Expandidos)

- **Endpoint:** `GET /api/v1/assinaturas/`
- **Autenticação:** Requer JWT (`Authorization: Bearer <access_token>`).
- **Parâmetros Query String (opcionais):** `?categoria=1`, `?moeda=USD`, `?search=Netflix`, `?page=1`.

**Resposta de Sucesso (`200 OK`)**
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id_assinatura": 12,
      "nome_servico": "Netflix",
      "valor": "55.90",
      "moeda": "BRL",
      "ciclo_cobranca": "MENSAL",
      "data_vencimento": "2026-10-15",
      "eh_free_trial": false,
      "data_limite_trial": null,
      "categoria": {
        "id_categoria": 1,
        "nome": "Streaming"
      },
      "pessoas_divisao": [
        {
          "id_divisao": 5,
          "id_pessoa": 3,
          "nome": "Lucas Silva",
          "percentual_cota": "50.00"
        }
      ]
    }
  ]
}
```

### 3.3. Cadastrar e Atualizar Assinatura (Escrita com ID Referencial)

- **Endpoints:** `POST /api/v1/assinaturas/` e `PUT /api/v1/assinaturas/{id}/`
- **Autenticação:** Requer JWT (`Authorization: Bearer <access_token>`).

**Requisição**
```json
{
  "id_categoria": 1,
  "nome_servico": "Spotify Premium",
  "valor": 21.90,
  "moeda": "BRL",
  "ciclo_cobranca": "MENSAL",
  "data_vencimento": "2026-10-20",
  "eh_free_trial": false
}
```

**Resposta de Sucesso (`201 Created`)**
```json
{
  "id_assinatura": 13,
  "id_categoria": 1,
  "nome_servico": "Spotify Premium",
  "valor": "21.90",
  "moeda": "BRL",
  "ciclo_cobranca": "MENSAL",
  "data_vencimento": "2026-10-20",
  "eh_free_trial": false,
  "data_limite_trial": null
}
```

### 3.4. Vincular Pessoa a uma Assinatura (UC09 — Divisão de Custos)

- **Endpoint:** `DELETE /api/v1/assinaturas/{id}/`
- **Autenticação:** Requer JWT (`Authorization: Bearer <access_token>`).
- **Resposta de Sucesso:** `204 No Content`.
- **Observação:** o campo `percentual_cota` não é enviado pelo cliente, o backend calcula automaticamente a parte igual entre todos os participantes vinculados à assinatura.

**Requisição**
```json
{
  "id_pessoa": 3,
  "tipo_divisao": "IGUALITARIA"
}
```

**Resposta de Sucesso (`201 Created`)**
```json
{
  "id_divisao": 5,
  "id_assinatura": 12,
  "id_pessoa": 3,
  "tipo_divisao": "IGUALITARIA",
  "percentual_cota": "50.00"
}
```

### 3.5. Remover Vínculo de Divisão de Custos

- **Endpoint:** `DELETE /api/v1/assinaturas/{id}/divisoes/{id_divisao}/`
- **Autenticação:** Requer JWT (`Authorization: Bearer <access_token>`).
- **Resposta de Sucesso:** `204 No Content`

### 3.6. Resumo do Dashboard (UC08)

- **Endpoint:** `GET /api/v1/dashboard/resumo/`
- **Autenticação:** Requer JWT (`Authorization: Bearer <access_token>`).

**Resposta de Sucesso (`200 OK`)**
```json
{
  "total_gastos_mensal_brl": "145.80",
  "sua_parte_mensal_brl": "72.90",
  "total_gastos_anual_brl": "1749.60",
  "sua_parte_anual_brl": "874.80",
  "total_assinaturas_ativas": 4,
  "cotacao_de_contingencia": false,
  "proximos_vencimentos": [
    {
      "id_assinatura": 12,
      "nome_servico": "Netflix",
      "data_vencimento": "2026-10-15",
      "valor_em_brl": "55.90"
    }
  ]
}
```

## 4. Tabela de Códigos de Status HTTP Utilizados

| Código Status | Significado | Aplicação na API |
| --- | --- | --- |
| `200 OK` | Sucesso | Retornado em consultas (`GET`), atualizações (`PUT`) e autenticação aceita. |
| `201 Created` | Criado | Retornado após o cadastro bem-sucedido de novos recursos (`POST`). |
| `204 No Content` | Sem Conteúdo | Retornado após a exclusão de um recurso ou vínculo (`DELETE`). |
| `400 Bad Request` | Requisição Inválida | Falhas de validação nos dados enviados (ex: `valor <= 0`). |
| `401 Unauthorized` | Não Autorizado | Token ausente, expirado ou inválido no cabeçalho HTTP. |
| `404 Not Found` | Não Encontrado | Recurso inexistente ou pertencente a outro usuário. |

## 5. Escopo Deliberado

- O **relatório de gastos (UC11)** é disponibilizado apenas pela interface web, não possuindo endpoint próprio na API REST. Decisão consciente do nosso grupo para manter a API focada nos dados estruturados do dashboard/resumo.
