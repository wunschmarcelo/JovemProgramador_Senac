"""
URL configuration for Site_Livraria project.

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
from Loja.views import listar_livros, lista_livros, adicionar_livro, novo_livro, editar_livro, excluir_livro

urlpatterns = [
    path('admin/', admin.site.urls),
    path('lista_livros', lista_livros, name="lista_livros"),
    path('adicionar/', adicionar_livro, name='adicionar_livro'),
    path('', listar_livros, name='listar_livros'),
    path('novo/', novo_livro, name='novo_livro'),
    path('editar/<int:id>/', editar_livro, name='editar_livro'),
    path('excluir/<int:id>/', excluir_livro, name='excluir_livro'),
]
