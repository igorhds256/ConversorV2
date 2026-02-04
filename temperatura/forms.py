from django import forms

class TemperaturaForm(forms.Form):
    temperatura = forms.FloatField(label='Temperatura')
    unidade_origem = forms.ChoiceField(label='De', choices=[
        ('C', 'Celsius'),
        ('F', 'Fahrenheit'),
        ('K', 'Kelvin'),
    ])
    unidade_destino = forms.ChoiceField(label='Para', choices=[
        ('C', 'Celsius'),
        ('F', 'Fahrenheit'),
        ('K', 'Kelvin'),
    ])