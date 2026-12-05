from rest_framework import serializers

from assinaturas.models import Assinatura, Categoria, PessoaVinculada, DivisaoAssinatura

# Maior número inteiro aceito pelo banco (ids acima disso não existem e causariam erro)
MAIOR_ID = 2147483647


# ------------------------------------------------------------------
# Categorias
# ------------------------------------------------------------------
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id_categoria', 'nome', 'descricao', 'cor_identificacao']


# Versão resumida, usada dentro da assinatura (só id e nome)
class CategoriaResumoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id_categoria', 'nome']


# ------------------------------------------------------------------
# Pessoas vinculadas
# ------------------------------------------------------------------
class PessoaVinculadaSerializer(serializers.ModelSerializer):
    class Meta:
        model = PessoaVinculada
        fields = ['id_pessoa', 'nome', 'email']

    # validate_<campo>: mesma ideia do clean_<campo> dos formulários
    def validate_nome(self, valor):
        valor = valor.strip()
        if len(valor) < 2:
            raise serializers.ValidationError('O nome deve ter pelo menos 2 caracteres.')
        return valor


# ------------------------------------------------------------------
# Divisão de custos
# ------------------------------------------------------------------
# Resposta completa de uma divisão (POST /assinaturas/{id}/divisoes/)
class DivisaoSerializer(serializers.ModelSerializer):
    id_assinatura = serializers.IntegerField(source='assinatura_id', read_only=True)
    id_pessoa = serializers.IntegerField(source='pessoa_id', read_only=True)

    class Meta:
        model = DivisaoAssinatura
        fields = ['id_divisao', 'id_assinatura', 'id_pessoa', 'tipo_divisao', 'percentual_cota']


# Divisão como aparece DENTRO da assinatura (com o nome da pessoa)
class DivisaoNaAssinaturaSerializer(serializers.ModelSerializer):
    id_pessoa = serializers.IntegerField(source='pessoa_id', read_only=True)
    nome = serializers.CharField(source='pessoa.nome', read_only=True)

    class Meta:
        model = DivisaoAssinatura
        fields = ['id_divisao', 'id_pessoa', 'nome', 'percentual_cota']


# Dados que o cliente ENVIA para vincular uma pessoa.
# O percentual NÃO é enviado: o servidor calcula (divisão igualitária).
class DivisaoEntradaSerializer(serializers.Serializer):
    id_pessoa = serializers.IntegerField(min_value=1, max_value=MAIOR_ID)
    tipo_divisao = serializers.ChoiceField(choices=['IGUALITARIA'], default='IGUALITARIA')


# ------------------------------------------------------------------
# Assinaturas
# Dois serializers: um para LER (com categoria e divisões expandidas)
# e outro para ESCREVER (a categoria entra só pelo id_categoria).
# ------------------------------------------------------------------
class AssinaturaLeituraSerializer(serializers.ModelSerializer):
    categoria = CategoriaResumoSerializer(read_only=True)
    pessoas_divisao = DivisaoNaAssinaturaSerializer(source='divisoes', many=True, read_only=True)

    class Meta:
        model = Assinatura
        fields = ['id_assinatura', 'nome_servico', 'valor', 'moeda', 'ciclo_cobranca',
                  'data_vencimento', 'eh_free_trial', 'data_limite_trial',
                  'categoria', 'pessoas_divisao']


class AssinaturaEscritaSerializer(serializers.ModelSerializer):
    # source='categoria_id' liga este campo à coluna id_categoria da assinatura
    id_categoria = serializers.IntegerField(source='categoria_id', min_value=1, max_value=MAIOR_ID)

    class Meta:
        model = Assinatura
        fields = ['id_assinatura', 'id_categoria', 'nome_servico', 'valor', 'moeda',
                  'ciclo_cobranca', 'data_vencimento', 'eh_free_trial', 'data_limite_trial']

    def validate_id_categoria(self, valor):
        if not Categoria.objects.filter(pk=valor).exists():
            raise serializers.ValidationError('Categoria não encontrada.')
        return valor

    def validate_nome_servico(self, valor):
        valor = valor.strip()
        if len(valor) < 2:
            raise serializers.ValidationError('O nome do serviço deve ter pelo menos 2 caracteres.')
        return valor

    def validate_valor(self, valor):
        if valor <= 0:
            raise serializers.ValidationError('O valor deve ser maior que zero.')
        return valor

    # validate(): regras que envolvem mais de um campo (igual ao clean() do formulário)
    def validate(self, dados):
        if self.instance is not None:   # alteração (PUT): campos ausentes mantêm o valor atual
            eh_free_trial = dados.get('eh_free_trial', self.instance.eh_free_trial)
            data_limite_trial = dados.get('data_limite_trial', self.instance.data_limite_trial)
        else:                           # criação (POST)
            eh_free_trial = dados.get('eh_free_trial', False)
            data_limite_trial = dados.get('data_limite_trial')

        if eh_free_trial and not data_limite_trial:
            raise serializers.ValidationError(
                {'data_limite_trial': ['Informe a data limite do período de teste.']})
        if not eh_free_trial:
            dados['data_limite_trial'] = None   # sem teste, não guarda data limite
        return dados


# ------------------------------------------------------------------
# Resumo do dashboard (só descreve o formato da resposta, para o Swagger)
# ------------------------------------------------------------------
class VencimentoSerializer(serializers.Serializer):
    id_assinatura = serializers.IntegerField()
    nome_servico = serializers.CharField()
    data_vencimento = serializers.DateField()
    valor_em_brl = serializers.CharField()


class ResumoSerializer(serializers.Serializer):
    total_gastos_mensal_brl = serializers.CharField()
    sua_parte_mensal_brl = serializers.CharField()
    total_gastos_anual_brl = serializers.CharField()
    sua_parte_anual_brl = serializers.CharField()
    total_assinaturas_ativas = serializers.IntegerField()
    cotacao_de_contingencia = serializers.BooleanField()
    proximos_vencimentos = VencimentoSerializer(many=True)
    