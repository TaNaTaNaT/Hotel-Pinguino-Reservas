from django.shortcuts import render, redirect
from . import forms
from .models import Usuario

def mostrar_registro_usuario(request):
    form = forms.RegistroUsuario()
    mensaje = None 

    if request.method == "POST":
        form = forms.RegistroUsuario(request.POST)
        if form.is_valid():
            rut = form.cleaned_data['rut']
            if Usuario.objects.filter(rut=rut).exists():
                mensaje = "Ya existe un usuario con este RUT."
            else:
                usuario = Usuario(
                    rut=rut,
                    nombre=form.cleaned_data['nombre'],
                    apellido=form.cleaned_data['apellido'],
                    fono=form.cleaned_data['fono'],
                    email=form.cleaned_data['email'],
                    contraseña=form.cleaned_data['contraseña']
                )
                usuario.save()
                mensaje = "Se ha registrado correctamente"  
                form = forms.RegistroUsuario()

    data = {'form': form, 'mensaje': mensaje}
    return render(request, 'template_registro_usuarios/registro_usuarios.html', data)
        