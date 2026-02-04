from django import forms

class MassaForm(forms.Form):
    massa = forms.FloatField(label='Massa')
    unidade_origem = forms.ChoiceField(label='De', choices = [
    ('kg', 'Quilogramas'),
    ('g', 'Gramas'),
    ('mg', 'Miligramas'),
    ('oz', 'Onças'),
    ('lb', 'Libras'),    
 ])
    unidade_destino = forms.ChoiceField(label='Para', choices = [
    ('kg', 'Quilogramas'),
    ('g', 'Gramas'),
    ('mg', 'Miligramas'),
    ('oz', 'Onças'),
    ('lb', 'Libras'),   
 ]) 