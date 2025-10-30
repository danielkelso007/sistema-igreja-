# gestao/urls.py
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Páginas de Entrada e Autenticação
    path('', views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),

    # Páginas de Conteúdo (agora unificadas)
    path('membros/', views.lista_membros, name='lista_membros'),
    path('eventos/', views.lista_eventos, name='lista_eventos'),
    path('avisos/', views.lista_avisos, name='lista_avisos'),
    path('financas/', views.lista_financas, name='lista_financas'),

    # Rotas de Ação (CRUD - Create, Read, Update, Delete)
    path('membros/cadastrar/', views.cadastrar_membro, name='cadastrar_membro'),
    path('membros/editar/<int:membro_id>/', views.editar_membro, name='editar_membro'),
    path('membros/excluir/<int:membro_id>/', views.excluir_membro, name='excluir_membro'),

    path('eventos/cadastrar/', views.cadastrar_evento, name='cadastrar_evento'),
    path('eventos/editar/<int:evento_id>/', views.editar_evento, name='editar_evento'),
    path('eventos/excluir/<int:evento_id>/', views.excluir_evento, name='excluir_evento'),

    path('avisos/cadastrar/', views.cadastrar_aviso, name='cadastrar_aviso'),
    # --- CORREÇÃO AQUI ---
    path('avisos/editar/<int:aviso_id>/', views.editar_aviso, name='editar_aviso'),
    path('avisos/excluir/<int:aviso_id>/', views.excluir_aviso, name='excluir_aviso'),

    path('financas/cadastrar/', views.cadastrar_lancamento, name='cadastrar_lancamento'),
    path('financas/editar/<int:lancamento_id>/', views.editar_lancamento, name='editar_lancamento'),
    path('financas/excluir/<int:lancamento_id>/', views.excluir_lancamento, name='excluir_lancamento'),
]