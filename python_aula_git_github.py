# 1. Instale o Django no terminal:
# pip install django

# 2. Crie um novo projeto Django no terminal:
# django-admin startproject meu_projeto

# 3. Entre na pasta do projeto:
# cd meu_projeto

# 4. Crie um novo app dentro do projeto:
# python manage.py startapp meu_app

# 5. Estrutura de arquivos principais:
# meu_projeto/
#   manage.py           # Comando para gerenciar o projeto
#   meu_projeto/
#     settings.py       # Configurações do projeto
#     urls.py           # Rotas principais do projeto
#   meu_app/
#     models.py         # Modelos (estrutura do banco de dados)
#     views.py          # Funções que respondem às requisições
#     urls.py           # Rotas do app (crie este arquivo)

# 6. Exemplo de modelo (meu_app/models.py):
from django.db import models

class Pessoa(models.Model):
    nome = models.CharField(max_length=100)  # Campo de texto
    idade = models.IntegerField()            # Campo numérico

    def __str__(self):
        return self.nome  # Retorna o nome ao exibir o objeto

# 7. Exemplo de view (meu_app/views.py):
from django.http import HttpResponse

def home(request):
    return HttpResponse("Olá, Django!")  # Retorna texto simples

# 8. Crie o arquivo de rotas do app (meu_app/urls.py):
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Rota para a view 'home'
]

# 9. Adicione o app nas configurações (meu_projeto/settings.py):
# INSTALLED_APPS = [
#     ...,
#     'meu_app',
# ]

# 10. Inclua as rotas do app nas rotas principais (meu_projeto/urls.py):
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('meu_app.urls')),  # Inclui as rotas do app
]

# 11. Execute as migrações para criar as tabelas no banco:
# python manage.py makemigrations
# python manage.py migrate

# 12. Rode o servidor de desenvolvimento:
# python manage.py runserver

# Agora acesse http://127.0.0.1:8000/ no navegador para ver sua primeira página Django!

# Cada linha acima foi comentada para explicar o que faz. 
# Recomendo criar os arquivos e seguir os passos



