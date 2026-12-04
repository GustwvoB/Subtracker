from datetime import date
from decimal import Decimal, ROUND_HALF_UP

from .models import Assinatura
from .services import ExchangeRateService

# Cálculos financeiros usados pelo Dashboard (UC08) e pelo Relatório (UC11).
# Tudo é convertido para reais (BRL) usando o ExchangeRateService.


def arredondar(valor):
    # 2 casas decimais, arredondando 0,005 para cima (como o filtro floatformat do template)
    return valor.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


# Só consulta o câmbio se existir alguma assinatura em moeda estrangeira
def obter_cotacoes_para(assinaturas):
    for a in assinaturas:
        if a.moeda != 'BRL':
            return ExchangeRateService().obter_cotacoes()   # (cotações, contingência)
    return {}, False


def cotacao_da(assinatura, cotacoes):
    if assinatura.moeda == 'BRL':
        return Decimal('1')
    return cotacoes[assinatura.moeda]


# Para cada assinatura, calcula (em reais) o valor total e a parte do dono no período
def calcular_linhas(assinaturas, cotacoes, periodo):
    linhas = []
    for a in assinaturas:
        if periodo == 'anual':
            valor_periodo = a.valor_anual()
        else:
            valor_periodo = a.valor_mensal()
        total = valor_periodo * cotacao_da(a, cotacoes)
        sua_parte = total * a.percentual_do_dono() / 100
        linhas.append({'assinatura': a, 'total': total, 'sua_parte': sua_parte})
    return linhas


def somar(linhas, campo):
    soma = Decimal('0')
    for linha in linhas:
        soma += linha[campo]
    return soma


# Funções usadas para ordenar listas
def total_da_categoria(item):
    return item['total']


def nome_do_grupo(grupo):
    return grupo['nome']


# ------------------------------------------------------------------
# Dados do Dashboard
# ------------------------------------------------------------------
def montar_resumo(usuario):
    assinaturas = list(Assinatura.objects.filter(usuario=usuario))
    cotacoes, contingencia = obter_cotacoes_para(assinaturas)
    linhas = calcular_linhas(assinaturas, cotacoes, 'mensal')

    mensal = somar(linhas, 'total')
    sua_parte_mensal = somar(linhas, 'sua_parte')

    # Gasto mensal agrupado por categoria
    por_categoria = {}
    for linha in linhas:
        categoria = linha['assinatura'].categoria
        if categoria.pk not in por_categoria:
            por_categoria[categoria.pk] = {
                'nome': categoria.nome,
                'cor': categoria.cor_identificacao or '#636E72',
                'total': Decimal('0'),
            }
        por_categoria[categoria.pk]['total'] += linha['total']

    categorias = list(por_categoria.values())
    categorias.sort(key=total_da_categoria, reverse=True)   # maior gasto primeiro
    for item in categorias:
        if mensal > 0:
            item['percentual'] = item['total'] / mensal * 100
        else:
            item['percentual'] = Decimal('0')
        item['barra'] = int(round(item['percentual']))   # inteiro (0 a 100) para a barra de progresso

    # Alertas: vencimentos e free trials nos próximos 7 dias, e vencidas
    proximos = []
    trials = []
    vencidas = 0
    for a in assinaturas:
        if a.esta_vencida():
            vencidas += 1
        if a.esta_proxima_do_vencimento():
            proximos.append({
                'assinatura': a,
                'dias': a.dias_para_vencer(),
                'valor_brl': a.calcular_valor_em_brl(cotacao_da(a, cotacoes)),
            })
        if a.trial_esta_acabando():
            trials.append({'assinatura': a, 'dias': (a.data_limite_trial - date.today()).days})

    return {
        'quantidade': len(assinaturas),
        'total_mensal': arredondar(mensal),
        'sua_parte_mensal': arredondar(sua_parte_mensal),
        'total_anual': arredondar(mensal * 12),
        'sua_parte_anual': arredondar(sua_parte_mensal * 12),
        'categorias': categorias,
        'proximos': proximos,
        'trials': trials,
        'vencidas': vencidas,
        'contingencia': contingencia,
    }


# ------------------------------------------------------------------
# Dados do Relatório
# ------------------------------------------------------------------
def montar_relatorio(assinaturas, periodo):
    assinaturas = list(assinaturas)
    cotacoes, contingencia = obter_cotacoes_para(assinaturas)
    linhas = calcular_linhas(assinaturas, cotacoes, periodo)

    # Agrupa as linhas por categoria, com subtotal de cada grupo
    grupos = {}
    for linha in linhas:
        categoria = linha['assinatura'].categoria
        if categoria.pk not in grupos:
            grupos[categoria.pk] = {
                'nome': categoria.nome,
                'cor': categoria.cor_identificacao or '#636E72',
                'linhas': [],
                'total': Decimal('0'),
                'sua_parte': Decimal('0'),
            }
        grupo = grupos[categoria.pk]
        grupo['linhas'].append(linha)
        grupo['total'] += linha['total']
        grupo['sua_parte'] += linha['sua_parte']

    lista_grupos = list(grupos.values())
    lista_grupos.sort(key=nome_do_grupo)

    # Maior gasto do período
    maior = None
    for linha in linhas:
        if maior is None or linha['total'] > maior['total']:
            maior = linha

    return {
        'grupos': lista_grupos,
        'quantidade': len(linhas),
        'total': arredondar(somar(linhas, 'total')),
        'sua_parte': arredondar(somar(linhas, 'sua_parte')),
        'maior': maior,
        'contingencia': contingencia,
    }
