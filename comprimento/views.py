from django.shortcuts import render
from .forms import ComprimentoForm
from .utils import converter_comprimento

def comprimento(request):
    resultado = None
    if request.method == 'POST':
        form = ComprimentoForm(request.POST)
        if form.is_valid():
            comprimento = form.cleaned_data['comprimento']
            unidade_origem = form.cleaned_data['unidade_origem']
            unidade_destino = form.cleaned_data['unidade_destino']
            resultado = converter_comprimento(comprimento, unidade_origem, unidade_destino)
    else:
        form = ComprimentoForm()

    return render(request ,'comprimento.html', {'form': form, 'resultado': resultado})

