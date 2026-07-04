"""
URL configuration for hotel_pinguino project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from pagina_principal.views import pagina_principal, sobre_nosotros
from inicioCliente.views import mostrar_login_cliente
from registroUsuarios.views import mostrar_registro_usuario

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', pagina_principal, name = 'pagina_principal'),  
    path('sobre_nosotros/', sobre_nosotros, name = 'sobre_nosotros'), 
    path('login_usuario/', mostrar_login_cliente, name = 'login_usuario'),
    path('registro_usuarios/', mostrar_registro_usuario, name = 'registro_usuarios'),
]