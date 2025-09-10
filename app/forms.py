from django import forms
from .models import Pessoa

class PessoaForm(form.ModelForm):
    class Meta:
        model = Pessoa
        fields = {'nome', 'idade', 'email'}