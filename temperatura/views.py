from django.shortcuts import render
from .forms import TemperaturaForm
from .utils import converter_temperatura

def temperatura(request):
    resultado = None
    if request.method == 'POST':
        form = TemperaturaForm(request.POST)
        if form.is_valid():
            temperatura = form.cleaned_data['temperatura']
            unidade_origem = form.cleaned_data['unidade_origem']
            unidade_destino = form.cleaned_data['unidade_destino']
            resultado = converter_temperatura(temperatura, unidade_origem, unidade_destino)
    else:
        form = TemperaturaForm()
    

    return render(request, 'temperatura.html', {'form': form, 'resultado': resultado})

