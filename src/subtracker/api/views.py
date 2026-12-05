from django.shortcuts import get_object_or_404
from rest_framework import viewsets, serializers, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter

from assinaturas.models import Assinatura, Categoria, PessoaVinculada, DivisaoAssinatura
from assinaturas.resumo import montar_resumo
from .serializers import (
    AssinaturaLeituraSerializer, AssinaturaEscritaSerializer, CategoriaSerializer,
    PessoaVinculadaSerializer, DivisaoSerializer, DivisaoEntradaSerializer, ResumoSerializer,
)


# ------------------------------------------------------------------
# Assinaturas  (CRUD + divisão de custos)
# ------------------------------------------------------------------
@extend_schema_view(
    list=extend_schema(
        summary='Lista as assinaturas do usuário',
        parameters=[
            OpenApiParameter('categoria', int, description='Filtra pelo id da categoria. Ex.: ?categoria=1'),
            OpenApiParameter('moeda', str, description='Filtra pela moeda: BRL, USD ou EUR. Ex.: ?moeda=USD'),
            OpenApiParameter('search', str, description='Busca pelo nome do serviço. Ex.: ?search=Netflix'),
        ],
    ),
)
class AssinaturaViewSet(viewsets.ModelViewSet):
    # Só os métodos previstos no contrato (PATCH não é oferecido)
    http_method_names = ['get', 'post', 'put', 'delete', 'head', 'options']
    # O id na URL precisa ter no máximo 9 dígitos (números gigantes viram 404)
    lookup_value_regex = r'\d{1,9}'

    def get_queryset(self):
        # (o Swagger monta o esquema sem usuário logado; devolvemos vazio nesse caso)
        if getattr(self, 'swagger_fake_view', False):
            return Assinatura.objects.none()

        # SEMPRE só as assinaturas do usuário logado: as de outros dão 404
        assinaturas = Assinatura.objects.filter(usuario=self.request.user)

        # Os filtros valem só para a listagem
        if self.action == 'list':
            categoria = self.request.query_params.get('categoria', '')
            moeda = self.request.query_params.get('moeda', '')
            search = self.request.query_params.get('search', '').strip()
            if categoria.isdigit() and len(categoria) <= 9:
                assinaturas = assinaturas.filter(categoria=int(categoria))
            if moeda:
                assinaturas = assinaturas.filter(moeda=moeda.upper())
            if search:
                assinaturas = assinaturas.filter(nome_servico__icontains=search)
        return assinaturas

    # Qual serializer usar: leitura (expandido) ou escrita (só ids)
    def get_serializer_class(self):
        if self.action in ('list', 'retrieve'):
            return AssinaturaLeituraSerializer
        return AssinaturaEscritaSerializer

    # Ao criar, o dono é o usuário do token (não vem no corpo da requisição)
    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

    # POST /assinaturas/{id}/divisoes/  -> vincula uma pessoa (UC09)
    @extend_schema(
        summary='Vincula uma pessoa à assinatura',
        description='A cota-parte (percentual_cota) é calculada automaticamente pelo servidor, '
                    'dividindo igualmente entre todos os participantes (incluindo o dono).',
        request=DivisaoEntradaSerializer,
        responses={201: DivisaoSerializer},
    )
    @action(detail=True, methods=['post'], url_path='divisoes')
    def criar_divisao(self, request, pk=None):
        assinatura = self.get_object()   # 404 se não existir ou for de outro usuário

        entrada = DivisaoEntradaSerializer(data=request.data)
        entrada.is_valid(raise_exception=True)   # se inválido, responde 400 sozinho

        # A pessoa precisa estar entre as pessoas vinculadas DESTE usuário
        pessoa = PessoaVinculada.objects.filter(
            usuario_dono=request.user, pk=entrada.validated_data['id_pessoa']).first()
        if pessoa is None:
            raise serializers.ValidationError(
                {'id_pessoa': ['Pessoa não encontrada entre as suas pessoas vinculadas.']})

        if DivisaoAssinatura.objects.filter(assinatura=assinatura, pessoa=pessoa).exists():
            raise serializers.ValidationError(
                {'id_pessoa': ['Essa pessoa já participa da divisão desta assinatura.']})

        divisao = DivisaoAssinatura.objects.create(
            assinatura=assinatura, pessoa=pessoa,
            tipo_divisao=entrada.validated_data['tipo_divisao'])
        assinatura.recalcular_divisoes()   # a cota de todos muda
        divisao.refresh_from_db()          # recarrega para trazer a cota já calculada
        return Response(DivisaoSerializer(divisao).data, status=status.HTTP_201_CREATED)

    # DELETE /assinaturas/{id}/divisoes/{id_divisao}/  -> remove o vínculo
    @extend_schema(
        summary='Remove uma pessoa da divisão',
        parameters=[OpenApiParameter('id_divisao', int, OpenApiParameter.PATH)],
        responses={204: None},
    )
    @action(detail=True, methods=['delete'], url_path=r'divisoes/(?P<id_divisao>\d{1,9})')
    def remover_divisao(self, request, pk=None, id_divisao=None):
        assinatura = self.get_object()
        divisao = get_object_or_404(DivisaoAssinatura, pk=id_divisao, assinatura=assinatura)
        divisao.delete()
        assinatura.recalcular_divisoes()   # quem ficou passa a pagar mais
        return Response(status=status.HTTP_204_NO_CONTENT)


# ------------------------------------------------------------------
# Categorias (somente leitura: quem cadastra é a equipe, pelo Django Admin)
# ------------------------------------------------------------------
class CategoriaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    lookup_value_regex = r'\d{1,9}'


# ------------------------------------------------------------------
# Pessoas vinculadas (listar e cadastrar)
# ------------------------------------------------------------------
class PessoaVinculadaViewSet(viewsets.ModelViewSet):
    http_method_names = ['get', 'post', 'head', 'options']
    serializer_class = PessoaVinculadaSerializer
    lookup_value_regex = r'\d{1,9}'

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return PessoaVinculada.objects.none()
        return PessoaVinculada.objects.filter(usuario_dono=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario_dono=self.request.user)


# ------------------------------------------------------------------
# Resumo do dashboard (UC08)
# ------------------------------------------------------------------
@extend_schema(summary='Resumo financeiro do usuário', responses=ResumoSerializer)
@api_view(['GET'])   # exige login: a permissão padrão (IsAuthenticated) vem do settings.py
def dashboard_resumo(request):
    # Os mesmos cálculos da tela de Dashboard (assinaturas/resumo.py)
    resumo = montar_resumo(request.user)

    proximos = []
    for item in resumo['proximos']:
        proximos.append({
            'id_assinatura': item['assinatura'].pk,
            'nome_servico': item['assinatura'].nome_servico,
            'data_vencimento': item['assinatura'].data_vencimento.isoformat(),
            'valor_em_brl': str(item['valor_brl']),
        })

    dados = {
        'total_gastos_mensal_brl': str(resumo['total_mensal']),
        'sua_parte_mensal_brl': str(resumo['sua_parte_mensal']),
        'total_gastos_anual_brl': str(resumo['total_anual']),
        'sua_parte_anual_brl': str(resumo['sua_parte_anual']),
        'total_assinaturas_ativas': resumo['quantidade'],
        'cotacao_de_contingencia': resumo['contingencia'],
        'proximos_vencimentos': proximos,
    }
    return Response(dados)
    