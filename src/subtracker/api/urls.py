from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

# O router cria sozinho as rotas de listar, detalhar, criar, alterar e excluir
router = DefaultRouter()
router.register('assinaturas', views.AssinaturaViewSet, basename='assinatura')
router.register('categorias', views.CategoriaViewSet, basename='categoria')
router.register('pessoas-vinculadas', views.PessoaVinculadaViewSet, basename='pessoa-vinculada')

urlpatterns = [
    # Autenticação JWT: obter e renovar o token
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('dashboard/resumo/', views.dashboard_resumo, name='dashboard_resumo'),
    path('', include(router.urls)),
]
