import logging
import os
from decimal import Decimal, InvalidOperation

import requests
from django.core.cache import cache

# registra mensagens de erro e aviso no log do servidor
logger = logging.getLogger(__name__)

class ExchangeRateService:
    """
    Serviço que consulta a cotação de USD e EUR em reais (BRL).

    Ordem de tentativa (para o sistema não quebrar se uma API falhar:
      1) Cache válido (TEMPO_CACHE)      -> responde rápido sem chamar API externa
      2) API principal (AwesomeAPI)      -> busca cotação atual com timeout
      3) API reserva (Frankfurter API)   -> alternativa caso a AwesomeAPI falhe (ex.: 429)
      4) Contingência nível 1            -> última cotação válida salva no cache
      5) Contingência nível 2            -> valores fixos de emergência (USD_DEFAULT / EUR_DEFAULT)
    """

    # Documentação oficial da API principal: https://docs.awesomeapi.com.br/api-de-moedas
    URL = 'https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL'
    # API pública reserva (sem chave de API): https://frankfurter.dev/
    URL_RESERVA = 'https://api.frankfurter.app/latest'

    MOEDAS = ['USD', 'EUR']

    TIMEOUT = 3          # segundos máximos aguardando resposta de cada API
    TEMPO_CACHE = 3600   # 1 hora para manter cotação válida em cache
    TEMPO_PAUSA = 300    # 5 minutos de pausa após falha geral das APIs (evita insistir em 429)

    CHAVE_CACHE = 'cotacoes_cambio'            # cotação fresca com expiração
    CHAVE_ULTIMA = 'cotacoes_cambio_ultima'    # última cotação válida conhecida
    CHAVE_FALHA = 'cotacoes_cambio_falha'      # marca falha recente das APIs externas

    # Cotação 'USD': Decimal('5.50'), 'EUR': Decimal('6.00')
    def obter_cotacoes(self):
        # 1) Verifica se já existe cotação válida no cache
        cotacoes = self.consultar_cache()
        if cotacoes:
            return cotacoes, False

        # 2) Se não houve falha recente registrada, consulta API principal e depois reserva
        if not cache.get(self.CHAVE_FALHA):
            try:
                cotacoes = self.consultar_api()
                cache.set(self.CHAVE_CACHE, cotacoes, self.TEMPO_CACHE)
                cache.set(self.CHAVE_ULTIMA, cotacoes, None)
                return cotacoes, False
            except (requests.RequestException, ValueError, KeyError, TypeError, InvalidOperation) as erro:
                logger.error('Falha ao obter cotações nas APIs externas: %s', erro)
                cache.set(self.CHAVE_FALHA, True, self.TEMPO_PAUSA)

        # 3 e 4) Contingência: última cotação conhecida ou valores padrão
        return self.consultar_fallback(), True

    # Cotação de uma única moeda (BRL sempre vale 1)
    def obter_cotacao(self, moeda):
        if moeda == 'BRL':
            return Decimal('1'), False
        cotacoes, contingencia = self.obter_cotacoes()
        return cotacoes[moeda], contingencia

    # Retorna as cotações do cache (ou None se expirado/inexistente)
    def consultar_cache(self):
        return cache.get(self.CHAVE_CACHE)

    # Tenta a AwesomeAPI primeiro; se falhar, tenta a API reserva antes de desistir
    def consultar_api(self):
        try:
            return self._consultar_awesomeapi()
        except (requests.RequestException, ValueError, KeyError, TypeError, InvalidOperation) as erro_principal:
            logger.warning('Falha na AwesomeAPI (%s). Tentando API reserva...', erro_principal)
            return self._consultar_api_reserva()

    # Consulta a AwesomeAPI e extrai 'bid' para USD-BRL e EUR-BRL
    def _consultar_awesomeapi(self):
        resposta = requests.get(self.URL, timeout=self.TIMEOUT)
        resposta.raise_for_status()
        dados = resposta.json()

        cotacoes = {}
        for moeda in self.MOEDAS:
            bid = Decimal(str(dados[moeda + 'BRL']['bid']))
            if not bid.is_finite() or bid <= 0:
                raise ValueError(f'Cotação inválida na AwesomeAPI para {moeda}: {bid}')
            cotacoes[moeda] = bid
        return cotacoes

    # Consulta a Frankfurter API como alternativa para USD->BRL e EUR->BRL
    def _consultar_api_reserva(self):
        cotacoes = {}
        for moeda in self.MOEDAS:
            resposta = requests.get(
                self.URL_RESERVA,
                params={'from': moeda, 'to': 'BRL'},
                timeout=self.TIMEOUT,
            )
            resposta.raise_for_status()
            dados = resposta.json()

            taxa = Decimal(str(dados['rates']['BRL']))
            if not taxa.is_finite() or taxa <= 0:
                raise ValueError(f'Cotação inválida na API reserva para {moeda}: {taxa}')
            cotacoes[moeda] = taxa
        return cotacoes

    # Última cotação salva; se não existir, usa valores fixos/variáveis de ambiente
    def consultar_fallback(self):
        ultima = cache.get(self.CHAVE_ULTIMA)
        if ultima:
            return ultima
        return {
            'USD': self._valor_padrao('USD_DEFAULT', '5.50'),
            'EUR': self._valor_padrao('EUR_DEFAULT', '6.00'),
        }

    # Lê valor padrão de variável de ambiente com segurança
    @staticmethod
    def _valor_padrao(nome_variavel, padrao):
        try:
            return Decimal(os.getenv(nome_variavel, padrao))
        except InvalidOperation:
            return Decimal(padrao)
