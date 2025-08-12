from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView,DeleteView
from bankknow.forms import SolucaoFaqForm, TipoFaqForm,FaqForm
from bankknow.models import Funcionario,TipoFaq,Faq,SolucaoFaq

#FUNCIONARIO
class FuncionarioListView(ListView):
    model = Funcionario
    template_name = 'funcionario/funcionario_list.html'
    context_object_name = 'funcionarios'
    paginate_by =8
    queryset = Funcionario.objects.order_by('-id')

class FuncionarioDetailView(DetailView):
    model = Funcionario
    context_object_name = 'funcionario'
    template_name = 'funcionario/funcionario_detail.html'

class FuncionarioCreateView(CreateView):
    model = Funcionario
    form_class = Funcionario
    template_name = 'funcionario/funcionario_form.html'
    success_url = reverse_lazy('funcionario_list')

class FuncionarioUpdateView(UpdateView):
    model = Funcionario
    fields = ['cod_gestao', 'senha_ges','tipo','nome','email']  
    template_name = 'funcionario/funcionario_form.html'
    success_url = reverse_lazy('funcionario_list')  

class FuncionarioDeleteView(DeleteView):
    model = Funcionario
    context_object_name = 'funcionarios'
    success_url = reverse_lazy('funcionario_list')  

#TIPOFAQ
class TipoFaqListView(ListView):
    model = TipoFaq
    template_name = 'tipofaq/tipofaq_list.html'

class TipoFaqDetailView(DetailView):
    model = TipoFaq
    template_name = 'tipofaq/tipofaq_detail.html'

class TipoFaqCreateView(CreateView):
    model = TipoFaq
    form_class = TipoFaqForm
    template_name = 'tipofaq/tipofaq_form.html'
    success_url = reverse_lazy('tipofaq_list')

class TipoFaqUpdateView(UpdateView):
    model = TipoFaq
    form_class = TipoFaqForm
    template_name = 'tipofaq/tipofaq_form.html'
    success_url = reverse_lazy('tipofaq_list')

class TipoFaqDeleteView(DeleteView):
    model = TipoFaq
    template_name = 'tipofaq/tipofaq_confirm_delete.html'
    success_url = reverse_lazy('tipofaq_list')

#FAQ
class FaqListView(ListView):
    model = Faq
    template_name = 'faq/faq_list.html'

class FaqDetailView(DetailView):
    model = Faq
    template_name = 'faq/faq_detail.html'

class FaqCreateView(CreateView):
    model = Faq
    form_class = FaqForm
    template_name = 'faq/faq_form.html'
    success_url = reverse_lazy('faq_list')

class FaqUpdateView(UpdateView):
    model = Faq
    form_class = FaqForm
    template_name = 'faq/faq_form.html'
    success_url = reverse_lazy('faq_list')  

class FaqDeleteView(DeleteView):
    model = Faq
    template_name = 'faq/faq_confirm_delete.html'
    success_url = reverse_lazy('faq_list')

#SOLUCAFAQ
class SolucaoFaqListView(ListView):
    model = SolucaoFaq
    template_name = 'solucaofaq/solucaofaq_list.html'

class SolucaoFaqDetailView(DetailView):
    model = SolucaoFaq
    template_name = 'solucaofaq/solucaofaq_detail.html'

class SolucaoFaqCreateView(CreateView):
    model = SolucaoFaq
    form_class = SolucaoFaqForm
    template_name = 'solucaofaq/solucaofaq_form.html'
    success_url = reverse_lazy('solucaofaq_list')

class SolucaoFaqUpdateView(UpdateView):
    model = SolucaoFaq
    form_class = SolucaoFaqForm
    template_name = 'solucaofaq/solucaofaq_form.html'
    success_url = reverse_lazy('solucaofaq_list')  

class SolucaoFaqDeleteView(DeleteView):
    model = SolucaoFaq
    template_name = 'solucaofaq/solucaofaq_confirm_delete.html'
    success_url = reverse_lazy('solucaofaq_list')