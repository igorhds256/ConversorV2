val_round = 6

def converter_massa(valor, unidade_origem, unidade_destino):
    if unidade_origem == 'kg':
        if unidade_destino == 'kg':
            valor = round(valor, val_round)
            return(f'{valor} Quilogramas').replace('.', ',')
        if unidade_destino == 'g':
            resultado = valor * 1000
            resultado = round(resultado, val_round)
            return(f'{resultado} Gramas').replace('.', ',')
        if unidade_destino == 'mg':
            resultado = valor * 1000000
            resultado = round(resultado, val_round)
            return(f'{resultado} Miligramas').replace('.', ',')
        if unidade_destino == 'oz':
            resultado = valor * 35.274  
            resultado = round(resultado, val_round)
            return(f'{resultado} Onças').replace('.', ',')
        if unidade_destino == 'lb':
            resultado = valor * 2.205
            resultado = round(resultado, val_round)
            return(f'{resultado} Libras').replace('.', ',')
    
    if unidade_origem == 'g':
        if unidade_destino == 'kg':
            resultado = valor * 0.001
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilogramas').replace('.', ',')
        if unidade_destino == 'g':
            valor = round(valor, val_round)
            return(f'{valor} Gramas').replace('.', ',')
        if unidade_destino == 'mg':
            resultado = valor * 1000
            resultado = round(resultado, val_round)
            return(f'{resultado} Miligramas').replace('.', ',')
        if unidade_destino == 'oz':
            resultado = valor * 0.0353
            resultado = round(resultado, val_round)
            return(f'{resultado} Onças').replace('.', ',')
        if unidade_destino == 'lb':
            resultado = valor * 0.0022
            resultado = round(resultado, val_round)
            return(f'{resultado} Libras').replace('.', ',')
        
    if unidade_origem == 'mg':  
        if unidade_destino == 'kg':
            resultado = valor * 0.000001
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilogramas').replace('.', ',')
        if unidade_destino == 'g':
            resultado = valor * 0.001
            resultado = round(resultado, val_round)
            return(f'{resultado} Gramas').replace('.', ',')
        if unidade_destino == 'mg':
            valor = round(valor, val_round)
            return(f'{valor} Miligramas').replace('.', ',')
        if unidade_destino == 'oz':
            resultado = valor * 0.0000353
            resultado = round(resultado, val_round)
            return(f'{resultado} Onças').replace('.', ',')
        if unidade_destino == 'lb':
            resultado = valor * 0.000022
            resultado = round(resultado, val_round)
            return(f'{resultado} Libras').replace('.', ',')
        
    if unidade_origem == 'oz':
        if unidade_destino == 'kg':
            resultado = valor * 0.0283
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilogramas').replace('.', ',')
        if unidade_destino == 'g':
            resultado = valor * 28.35
            resultado = round(resultado, val_round)
            return(f'{resultado} Gramas').replace('.', ',')
        if unidade_destino == 'mg':
            resultado = valor * 28349.523
            resultado = round(resultado, val_round)
            return(f'{resultado} Miligramas').replace('.', ',')
        if unidade_destino == 'oz':
            valor = round(valor, val_round)
            return(f'{valor} Onças').replace('.', ',')
        if unidade_destino == 'lb':
            resultado = valor * 0.0625
            resultado = round(resultado, val_round)
            return(f'{resultado} Libras').replace('.', ',')

    if unidade_origem == 'lb':
        if unidade_destino == 'kg':
            resultado = valor * 0.454
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilogramas').replace('.', ',')
        if unidade_destino == 'g':
            resultado = valor * 453.592
            resultado = round(resultado, val_round)
            return(f'{resultado} Gramas').replace('.', ',')
        if unidade_destino == 'mg':
            resultado = valor * 453592.37
            resultado = round(resultado, val_round)
            return(f'{resultado} Miligramas').replace('.', ',')
        if unidade_destino == 'oz':
            resultado = valor * 16
            resultado = round(resultado, val_round)
            return(f'{resultado} Onças').replace('.', ',')
        if unidade_destino == 'lb':
            valor = round(valor, val_round)
            return(f'{valor} Libras').replace('.', ',')

        