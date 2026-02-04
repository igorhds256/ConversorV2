from django.shortcuts import render
from .forms import MassaForm
from .utils import converter_massa

# Create your views here.

def massa(request):
    resultado  = None
    if request.method == 'POST':
        form = MassaForm(request.POST)
        if form.is_valid():
            massa = form.cleaned_data['massa']
            unidade_origem = form.cleaned_data['unidade_origem']
            unidade_destino = form.cleaned_data['unidade_destino']
            resultado = converter_massa(massa, unidade_origem, unidade_destino)
    else:
        form = MassaForm()
    return render(request, 'massa.html', {'form': form, 'resultado': resultado})