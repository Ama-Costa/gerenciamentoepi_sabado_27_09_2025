from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Colaborador
from .forms import ColaboradorForm
from .models import EquipamentoEmprestimo

# Create your views here.
def relatorio_emprestimos(request):
    nome = request.GET.get('nome')
    emprestimos = EquipamentoEmprestimo.objects.all()
    if nome:
        emprestimos = emprestimos.filter(colaborador__nome__icontains=nome)
    return render(request, 'colaboradores/relatorio.html', {'emprestimos': emprestimos})

def cadastrar_colaborador(request):
    if request.method == 'POST':
        form = ColaboradorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Colaborador cadastrado com sucesso!')
            return redirect('cadastrar_colaborador')  # volta para a mesma página
        else:
            messages.error(request, 'Erro ao cadastrar colaborador.')
    else:
        form = ColaboradorForm()
    return render(request, 'colaboradores/cadastrar.html', {'form': form})

def cadastrar_colaborador(request):
    if request.method == 'POST':
        form = ColaboradorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Colaborador cadastrado com sucesso!')
            return redirect('cadastrar_colaborador') # volta para a mesma página
        else:
            messages.error(request, 'Erro ao cadastrar colaborador.')
    else:
        form = ColaboradorForm()
    return render(request, 'colaboradores/cadastrar.html', {'form': form})

def editar_colaborador(request, id):
    colaborador = Colaborador.objects.get(id=id)
    if request.method == 'POST':
        form = ColaboradorForm(request.POST, instance=colaborador)
        if form.is_valid():
            form.save()
            messages.success(request, 'Colaborador atualizado com sucesso!')
            return redirect('editar_colaborador', id=id)
    else:
        form = ColaboradorForm(instance=colaborador)
    return render(request, 'colaboradores/editar.html', {'form': form})

def excluir_colaborador(request, id):
    colaborador = Colaborador.objects.get(id=id)
    if request.method == 'POST':
        colaborador.delete()
        messages.success(request, 'Colaborador excluído com sucesso!')
        return redirect('cadastrar_colaborador')
    return render(request, 'colaboradores/confirmar_exclusao.html', {'colaborador': colaborador})