from django.shortcuts import render

# Create your views here.
def pagina_principal(request):
    return render(request, 'template_pagina_principal/pagina_principal.html')

def sobre_nosotros(request):
    return render(request, 'template_pagina_principal/sobre_nosotros.html')