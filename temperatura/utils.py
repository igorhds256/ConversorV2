def converter_temperatura(valor, unidade_origem, unidade_destino):
    if unidade_origem == 'C':
        if unidade_destino == 'C':
            return(f'{valor:.2f}  graus Celsius').replace('.', ',')
        elif unidade_destino == 'F':
            resultado = (valor * 9/5) + 32
            return(f'{resultado:.2f} graus fahrenheit').replace('.', ',')
        elif unidade_destino == 'K':
            resultado = valor + 273.15
            return(f'{resultado:.2f} Kelvin ').replace('.', ',')
    elif unidade_origem == 'F':
        if unidade_destino == 'F':
            return(f'{valor:.2f}  graus fahrenheit').replace('.', ',')
        elif unidade_destino == 'C':
            resultado = (valor - 32) * 5/9
            return(f'{resultado:.2f} graus Celsius').replace('.', ',')
        elif unidade_destino == 'K':
            resultado = (valor - 32) * 5/9 + 273.15
            return(f'{resultado:.2f} Kelvin').replace('.', ',')
    elif unidade_origem == 'K':
        if unidade_destino == 'K':
            return(f'{valor:.2f}  Kelvin').replace('.', ',')
        elif unidade_destino == 'C':
            resultado = valor - 273.15
            return(f'{resultado:.2f} graus Celsius').replace('.', ',')
        elif unidade_destino == 'F':
            resultado = (valor - 273.15) * 9/5 + 32
            return(f'{resultado:.2f} graus fahrenheit').replace('.', ',')