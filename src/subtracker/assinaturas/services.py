import logging
import os
from decimal import Decimal, InvalidOperation

import requests                          # biblioteca vista na aula de Fundamentos Web
from django.core.cache import cache      # cache do Django (guarda valores na memória)

# logger: registra mensagens (erros, avisos) no console do servidor
logger = logging.getLogger(__name__)


class ExchangeRateService:
    """
    Serviço que consulta a cotação de USD e EUR em reais na AwesomeAPI.

    Ordem de tentativa (para o sistema NUNCA quebrar por causa da API externa):
      1) cache de 1 hora         -> rápido, não chama a API
      2) AwesomeAPI (timeout 3s) -> cotação atual
      3) contingência nível 1    -> última cotação que deu certo (mesmo vencida)
      4) contingência nível 2    -> valores fixos de emergência (USD_DEFAULT / EUR_DEFAULT)
    """

    # Documentação oficial: https://docs.awesomeapi.com.br/api-de-moedas
    URL = 'https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL'
    MOEDAS = ['USD', 'EUR']

    TIMEOUT = 3          # segundos esperando a API responder
    TEMPO_CACHE = 3600   # 1 hora (em segundos)
    TEMPO_PAUSA = 60     # após uma falha, não tenta de novo por 1 minuto

    # Nomes ("chaves") das gavetas do cache
    CHAVE_CACHE = 'cotacoes_cambio'            # cotação fresca (expira em 1 hora)
    CHAVE_ULTIMA = 'cotacoes_cambio_ultima'    # última que deu certo (nunca expira)
    CHAVE_FALHA = 'cotacoes_cambio_falha'      # marca "a API falhou há pouco"

    # ------------------------------------------------------------
    # Método principal: devolve (cotações, contingência)
    #   cotações     -> {'USD': Decimal('5.50'), 'EUR': Decimal('6.00')}
    #   contingência -> True se o valor NÃO é o atual da API (para avisar o usuário)
    # ------------------------------------------------------------
    def obter_cotacoes(self):
        # 1) Cache fresco
        cotacoes = self.consultar_cache()
        if cotacoes:
            return cotacoes, False

        # 2) API (a menos que ela tenha falhado há menos de 1 minuto)
        if not cache.get(self.CHAVE_FALHA):
            try:
                cotacoes = self.consultar_api()
                cache.set(self.CHAVE_CACHE, cotacoes, self.TEMPO_CACHE)
                cache.set(self.CHAVE_ULTIMA, cotacoes, None)   # None = nunca expira
                return cotacoes, False
            except (requests.RequestException, ValueError, KeyError, TypeError, InvalidOperation) as erro:
                # Timeout, sem internet, erro HTTP (inclusive 429 = limite de requisições),
                # resposta que não é JSON, campo faltando ou número inválido.
                logger.error('Falha ao consultar a AwesomeAPI: %s', erro)
                cache.set(self.CHAVE_FALHA, True, self.TEMPO_PAUSA)

        # 3 e 4) Contingência
        return self.consultar_fallback(), True

    # Cotação de UMA moeda. Reais valem 1 e não consultam nada.
    def obter_cotacao(self, moeda):
        if moeda == 'BRL':
            return Decimal('1'), False
        cotacoes, contingencia = self.obter_cotacoes()
        return cotacoes[moeda], contingencia

    # Devolve o que está no cache (ou None se vazio/expirado)
    def consultar_cache(self):
        return cache.get(self.CHAVE_CACHE)

    # Chama a AwesomeAPI. Se algo der errado, levanta exceção (tratada em obter_cotacoes)
    def consultar_api(self):
        resposta = requests.get(self.URL, timeout=self.TIMEOUT)
        resposta.raise_for_status()   # status 4xx/5xx vira exceção
        dados = resposta.json()       # se não for JSON, levanta ValueError

        cotacoes = {}
        for moeda in self.MOEDAS:
            # A resposta tem as chaves 'USDBRL' e 'EURBRL'; usamos o campo 'bid' (compra)
            bid = Decimal(str(dados[moeda + 'BRL']['bid']))
            if not bid.is_finite() or bid <= 0:
                raise ValueError(f'cotação inválida para {moeda}: {bid}')
            cotacoes[moeda] = bid
        return cotacoes

    # Contingência: última cotação conhecida; se não houver, valores fixos
    def consultar_fallback(self):
        ultima = cache.get(self.CHAVE_ULTIMA)
        if ultima:
            return ultima
        return {
            'USD': self._valor_padrao('USD_DEFAULT', '5.50'),
            'EUR': self._valor_padrao('EUR_DEFAULT', '6.00'),
        }

    # Lê o valor padrão da variável de ambiente (se estiver inválida, usa o padrão do código)
    @staticmethod
    def _valor_padrao(nome_variavel, padrao):
        try:
            return Decimal(os.getenv(nome_variavel, padrao))
        except InvalidOperation:
            return Decimal(padrao)
