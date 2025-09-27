"""
URL configuration for gerenciamento_epi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from django.contrib.auth import (views as auth_views,)  # ✅ importação das views de autenticação
from controle_epi import views  # ✅ importação das views do app controle_epi
from colaboradores import views as colaborador_views
from equipamentos import views as equipamentos_views
from controleepi import views as controleepi_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="/login/"), name="logout"),
    path("", views.home, name="home"),  # ✅ tela inicial protegida
    path('colaboradores/cadastrar/', colaborador_views.cadastrar_colaborador, name='cadastrar_colaborador'),
    path('colaboradores/relatorio/', colaborador_views.relatorio_emprestimos, name='relatorio_emprestimos'),
    path('colaboradores/editar/<int:id>/', colaborador_views.editar_colaborador, name='editar_colaborador'),
    path('colaboradores/excluir/<int:id>/', colaborador_views.excluir_colaborador, name='excluir_colaborador'),
    path('equipamentos/cadastrar/', equipamentos_views.cadastrar_equipamento, name='cadastrar_equipamento'),
    path('equipamentos/editar/<int:id>/', equipamentos_views.editar_equipamento, name='editar_equipamento'),
    path('equipamentos/excluir/<int:id>/', equipamentos_views.excluir_equipamento, name='excluir_equipamento'),
    path('equipamentos/', equipamentos_views.listar_equipamentos, name='listar_equipamentos'),
    path('controleepi/', controleepi_views.listar_controle_epi, name='listar_controle_epi'),
    path('controleepi/cadastrar/', controleepi_views.cadastrar_controle_epi, name='cadastrar_controle_epi'),
    path('controleepi/editar_status/<int:id>/', controleepi_views.editar_status_epi, name='editar_status_epi'),
    path('controleepi/relatorio/', controleepi_views.relatorio_controle_epi, name='relatorio_controle_epi'),
]
