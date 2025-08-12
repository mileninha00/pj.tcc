from django import forms
from .models import Funcionario,TipoFaq,Faq, SolucaoFaq

class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = '__all__'

class TipoFaqForm(forms.ModelForm):
    class Meta:
        model = TipoFaq
        fields = '__all__'

class FaqForm(forms.ModelForm):
    class Meta:
        model= Faq
        fields = '__all__'

class SolucaoFaqForm(forms.ModelForm):
    class Meta:
        model = SolucaoFaq
        fields = '__all__'