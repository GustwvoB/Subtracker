# Plano de Integração Externa

## 1. API Escolhida e Finalidade

- **API Externa:** AwesomeAPI (Economia / Cotação de Moedas).
- **Finalidade:** Obter as taxas de câmbio atualizadas de moedas estrangeiras (USD e EUR) em relação ao Real (BRL). Essa integração permite que o SubTracker converta e mostre em tempo real o valor total das assinaturas internacionais cadastradas pelo usuário em Reais (R$), no Dashboard e nos relatórios de gastos (UC08 e UC10).

## 2. Endpoints Consumidos e Parâmetros

- **Método HTTP:** `GET`
- **URL / Endpoint:** `https://economia.awesomeapi.com.br/json/last/{MOEDA_ORIGEM}-{MOEDA_DESTINO}`
- **Exemplo de chamada múltipla (USD e EUR para BRL):**
  ```
  GET https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL
  ```
- **Moedas suportadas:** `USD` (Dólar Americano) e `EUR` (Euro), alinhadas ao domínio de `moeda` definido no Modelo de Dados.

## 3. Estrutura dos Dados Utilizados

- **Campo utilizado como cotação:** `bid` (preço de compra), indicador mais adequado para estimar a conversão em Reais das assinaturas em moeda estrangeira.

**Estrutura de resposta mapeada:**
```json
{
  "USDBRL": {
    "code": "USD",
    "codein": "BRL",
    "name": "Dólar Americano/Real Brasileiro",
    "bid": "5.5042",
    "ask": "5.5058",
    "timestamp": "1728000000",
    "create_date": "2026-10-03 21:00:00"
  },
  "EURBRL": {
    "code": "EUR",
    "codein": "BRL",
    "name": "Euro/Real Brasileiro",
    "bid": "6.0215",
    "ask": "6.0230",
    "timestamp": "1728000000",
    "create_date": "2026-10-03 21:00:00"
  }
}
```

## 4. Autenticação, Limites e Estratégia de Cache

- **Autenticação:** não exige chave de API (endpoint público).
- **Limites de uso (rate limit):** a versão gratuita da AwesomeAPI impõe limite de requisições por minuto, podendo retornar `429 Too Many Requests` em caso de excesso de consultas ou compartilhamento de IP na hospedagem.
- **Estratégia de frequência e caching (otimização):**
  - Para evitar estouro do rate limit, manter o cache persistido mesmo entre reinicializações de instância e reduzir a latência, o backend Django utiliza o **`DatabaseCache`** (tabela de cache no próprio banco de dados), com expiração de 1 hora (`3600` segundos), sem necessidade de serviço externo adicional como Redis.
  - Quando o usuário acessa o sistema, o serviço `ExchangeRateService` verifica primeiro o `DatabaseCache`:
    - **Cache Hit:** retorna o valor em cache imediatamente, evitando chamada HTTP externa.
    - **Cache Miss:** executa o fluxo de consulta externa e atualiza o cache e a última cotação válida salva.

## 5. Tratamento de Indisponibilidade, Pausa e Fallback

Para assegurar a resiliência do sistema caso a AwesomeAPI esteja inacessível, apresente falha de rede ou atinja o rate limit (`429`), o `ExchangeRateService` executa o seguinte fluxo:

1. **Timeout HTTP:** as requisições externas possuem tempo limite curto (3 segundos) para evitar travamento da aplicação.
2. **API reserva (Frankfurter API):** caso a AwesomeAPI falhe, retorne erro ou atinja limite de requisições, o serviço tenta obter as cotações na **Frankfurter API** como alternativa de contingência.
3. **Pausa após falha (`300` segundos):** se as consultas externas falharem, o serviço registra uma pausa de 5 minutos (`300`s) no cache para não insistir repetidamente em APIs indisponíveis ou limitadas.
4. **Contingência de valores:** se não houver cache válido disponível no momento, o sistema utiliza a última cotação válida armazenada ou os valores padrão configurados nas variáveis de ambiente (`USD_DEFAULT=5.50` e `EUR_DEFAULT=6.00`), sinalizando na interface que se trata de cotação de contingência, sem gerar erro `500` ao usuário.
5. **Log de auditoria:** falhas de comunicação são registradas nos logs do servidor (`logger.error` / `warning`) para acompanhamento técnico, mantendo a navegação estável.

## 6. Referências da Documentação Oficial

- Documentação técnica da API: https://docs.awesomeapi.com.br/api-de-moedas
- Portal da API: https://awesomeapi.com.br
