from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Equipamento
from .forms import EquipamentoForm

# Create your views here.

# Cadastro
def cadastrar_equipamento(request):
    if request.method == 'POST':
        form = EquipamentoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipamento cadastrado com sucesso!')
            return redirect('listar_equipamento')
        else:
            messages.error(request, 'Erro ao cadastrar equipamento.')
    else:
        form = EquipamentoForm()
    return render(request, 'equipamentos/cadastrar.html', {'form': form})

# Edição
def editar_equipamento(request, id):
    equipamento = get_object_or_404(Equipamento, id=id)
    if request.method == 'POST':
        form = EquipamentoForm(request.POST, instance=equipamento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipamento atualizado com sucesso!')
            return redirect('editar_equipamento', id=id)
    else:
        form = EquipamentoForm(instance=equipamento)
    return render(request, 'equipamentos/editar.html', {'form': form, 'equipamento': equipamento}) 

# Exclusão
def excluir_equipamento(request, id):
    equipamento = get_object_or_404(Equipamento, id=id)
    if request.method == 'POST':
        equipamento.delete()
        messages.success(request, 'Equipamento excluído com sucesso!')
        return redirect('cadastrar_equipamento')
    return render(request, 'equipamentos/confirmar_exclusao.html', {'equipamento': equipamento})

def listar_equipamentos(request):
    busca = request.GET.get('busca')
    equipamentos = Equipamento.objects.all()
    if busca:
        equipamentos = equipamentos.filter(nome__icontains=busca)
    return render(request, 'equipamentos/listar.html', {'equipamentos': equipamentos})