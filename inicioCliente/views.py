from django.shortcuts import render

# Create your views here.
def mostrar_login_cliente(request):
    return render(request, 'template_inicio_cliente/login_cliente.html')


