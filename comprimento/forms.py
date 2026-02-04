from django import forms

class ComprimentoForm(forms.Form):
    comprimento = forms.FloatField(label='Comprimento')
    unidade_origem = forms.ChoiceField(label='De', choices = [
    ('km', 'Quilômetro'),
    ('m', 'Metro'),
    ('cm', 'Centímetro'),
    ('mm', 'Milímetro'),
    ('mi', 'Milha'),
    ('jd', 'Jarda'),
    ('in', 'Polegada'),
    ('ft', 'Pé'),
])
    unidade_destino = forms.ChoiceField(label='Para', choices=[
    ('km', 'Quilômetro'),
    ('m', 'Metro'),
    ('cm', 'Centímetro'),
    ('mm', 'Milímetro'),
    ('mi', 'Milha'),
    ('jd', 'Jarda'),
    ('in', 'Polegada'),
    ('ft', 'Pé'),
    ])