from django import forms
from .models import ControleEPI
from datetime import date
class ControleEPIForm(forms.ModelForm):
    class Meta:
        model = ControleEPI
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super(ControleEPIForm, self).__init__(*args, **kwargs)

        if not self.instance.pk:
        # Cadastrando novo -> oculta Devolvido, Danificado e Perdido

            self.fields['status'].choices = [
                choice for choice in self.fields['status'].choices
                if choice[0] in ['Emprestado', 'Em Uso', 'Fornecido']
]
            
def clean_data_prevista_devolucao(self):
    data_prevista = self.cleaned_data.get('data_prevista_devolucao')
    if data_prevista <= date.today():
        raise forms.ValidationError("A data prevista para devolução deve ser posterior à data atual.")
    return data_prevista