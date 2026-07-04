from django import forms
from django.core import validators

class RegistroUsuario(forms.Form):

    rut = forms.CharField(validators = [
        validators.MinLengthValidator(10), validators.MaxLengthValidator(10)
    ])

    nombre = forms.CharField(validators = [
        validators.MinLengthValidator(5), validators.MaxLengthValidator(30)
    ])

    apellido = forms.CharField(validators = [
        validators.MinLengthValidator(10), validators.MaxLengthValidator(50)
    ])

    fono = forms.CharField(required = False)

    email = forms.CharField(widget = forms.EmailInput)

    contraseña = forms.CharField(widget = forms.PasswordInput)
    confirmar_contraseña = forms.CharField(widget = forms.PasswordInput)

    rut.widget.attrs['class'] = 'form-control'
    nombre.widget.attrs['class'] = 'form-control'
    apellido.widget.attrs['class'] = 'form-control'
    fono.widget.attrs['class'] = 'form-control'
    email.widget.attrs['class'] = 'form-control'
    contraseña.widget.attrs['class'] = 'form-control'
    confirmar_contraseña.widget.attrs['class'] = 'form-control'


    def clean(self):
        cleaned_data = super().clean()
        contraseña = cleaned_data.get("contraseña")
        confirmar_contraseña = cleaned_data.get("confirmar_contraseña")

        if contraseña and confirmar_contraseña and contraseña != confirmar_contraseña:
            self.add_error("confirmar_contraseña", "Las contraseñas no coinciden")

        return cleaned_data




