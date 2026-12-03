"""
URL configuration for the recipe app.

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

from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('inserirreceita/', views.inserir, name='inserirreceita'),
    path('procurar/', views.procurar, name='procurar'),
    path('favoritos/', views.favoritos, name='favoritos'),
    path('receita/<int:pk>/', views.recipe, name='detalhesdareceita'),
    path('like/<int:pk>/', views.like_receita, name='like_receita'),
    path('favorito/<int:pk>/', views.alternar_favorito, name='alternar_favorito'),
]
