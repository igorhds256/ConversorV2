val_round = 6

def converter_comprimento(valor, unidade_origem, unidade_destino):
    if unidade_origem == 'km':
        if unidade_destino == 'km':
            valor = round(valor, val_round)
            return(f'{valor} Quilômetros').replace('.', ',')
        elif unidade_destino == 'm':
            resultado = valor * 1000
            resultado = round(resultado, val_round)
            return(f'{resultado} Metros').replace('.', ',')
        elif unidade_destino == 'cm': 
            resultado = valor * 100000
            resultado = round(resultado, val_round)
            return(f'{resultado} Centímetros').replace('.', ',')
        elif unidade_destino == 'mm':
            resultado = valor * 1000000
            resultado = round(resultado, val_round)
            return(f'{resultado} Milímetro').replace('.', ',')
        elif unidade_destino == 'mi':
            resultado = valor * 0.621
            resultado = round(resultado, val_round)
            return(f'{resultado} Milhas').replace('.', ',')
        elif unidade_destino == 'jd':
            resultado = valor * 1093.613
            resultado = round(resultado, val_round)
            return(f'{resultado} Jardas').replace('.', ',')
        elif unidade_destino == 'in':
            resultado = valor * 39370.079
            resultado = round(resultado, val_round)
            return(f'{resultado} Polegadas').replace('.', ',')
        elif unidade_destino == 'ft':
            resultado = valor * 3280.84
            resultado = round(resultado, val_round)
            return(f'{resultado} Pés').replace('.', ',')      
    
    if unidade_origem == 'm':
        if unidade_destino == 'km':
            resultado = valor * 0.001
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilômetros').replace('.', ',')
        elif unidade_destino == 'm':
            valor = round(valor, val_round)
            return(f'{valor} Metros').replace('.', ',')
        elif unidade_destino == 'cm': 
            resultado = valor * 100
            resultado = round(resultado, val_round)
            return(f'{resultado} Centímetros').replace('.', ',')
        elif unidade_destino == 'mm':
            resultado = valor * 1000
            resultado = round(resultado, val_round)
            return(f'{resultado} Milímetro').replace('.', ',')
        elif unidade_destino == 'mi':
            resultado = valor * 0.000621
            resultado = round(resultado, val_round)
            return(f'{resultado} Milhas').replace('.', ',')
        elif unidade_destino == 'jd':
            resultado = valor * 1.094
            resultado = round(resultado, val_round)
            return(f'{resultado} Jardas').replace('.', ',')
        elif unidade_destino == 'in':
            resultado = valor * 39.37
            resultado = round(resultado, val_round)
            return(f'{resultado} Polegadas').replace('.', ',')
        elif unidade_destino == 'ft':
            resultado = valor * 3.281
            resultado = round(resultado, val_round)
            return(f'{resultado} Pés').replace('.', ',')
    
    if unidade_origem == 'cm':
        if unidade_destino == 'km':
            resultado = valor * 0.00001
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilômetros').replace('.', ',')
        elif unidade_destino == 'm':
            resultado = valor * 0.01
            resultado = round(resultado, val_round)
            return(f'{resultado} Metros').replace('.', ',')
        elif unidade_destino == 'cm': 
            valor = round(valor, val_round)
            return(f'{valor} Centímetros').replace('.', ',')
        elif unidade_destino == 'mm':
            resultado = valor * 10
            resultado = round(resultado, val_round)
            return(f'{resultado} Milímetro').replace('.', ',')
        elif unidade_destino == 'mi':
            resultado = valor * 0.00000621
            resultado = round(resultado, val_round)
            return(f'{resultado} Milhas').replace('.', ',')
        elif unidade_destino == 'jd':
            resultado = valor * 0.0109
            resultado = round(resultado, val_round)
            return(f'{resultado} Jardas').replace('.', ',')
        elif unidade_destino == 'in':
            resultado = valor * 0.394
            resultado = round(resultado, val_round)
            return(f'{resultado} Polegadas').replace('.', ',')
        elif unidade_destino == 'ft':
            resultado = valor * 0.0328
            resultado = round(resultado, val_round)
            return(f'{resultado} Pés').replace('.', ',')
    
    if unidade_origem == 'mm':
        if unidade_destino == 'km':
            resultado = valor * 0.000001
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilômetros').replace('.', ',')
        elif unidade_destino == 'm':
            resultado = valor * 0.001
            resultado = round(resultado, val_round)
            return(f'{resultado} Metros').replace('.', ',')
        elif unidade_destino == 'cm': 
            resultado = valor * 0.1
            resultado = round(resultado, val_round)
            return(f'{resultado} Centímetros').replace('.', ',')
        elif unidade_destino == 'mm':
            valor = round(valor, val_round)
            return(f'{valor} Milímetro').replace('.', ',')
        elif unidade_destino == 'mi':
            resultado = valor * 6.21e-7
            resultado = round(resultado, val_round)
            return(f'{resultado} Milhas').replace('.', ',')
        elif unidade_destino == 'jd':
            resultado = valor * 0.00109
            resultado = round(resultado, val_round)
            return(f'{resultado} Jardas').replace('.', ',')
        elif unidade_destino == 'in':
            resultado = valor * 0.0394
            resultado = round(resultado, val_round)
            return(f'{resultado} Polegadas').replace('.', ',')
        elif unidade_destino == 'ft':
            resultado = valor * 0.00328
            resultado = round(resultado, val_round)
            return(f'{resultado} Pés').replace('.', ',')
        
    if unidade_origem == 'mi':
        if unidade_destino == 'km':
            resultado = valor * 1.609
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilômetros').replace('.', ',')
        elif unidade_destino == 'm':
            resultado = valor * 1609.344
            resultado = round(resultado, val_round)
            return(f'{resultado} Metros').replace('.', ',')
        elif unidade_destino == 'cm': 
            resultado = valor * 160934.4
            resultado = round(resultado, val_round)
            return(f'{resultado} Centímetros').replace('.', ',')
        elif unidade_destino == 'mm':
            resultado = valor * 1609344
            resultado = round(resultado, val_round)
            return(f'{resultado} Milímetro').replace('.', ',')
        elif unidade_destino == 'mi':
            valor = round(valor, val_round)
            return(f'{valor} Milhas').replace('.', ',')
        elif unidade_destino == 'jd':
            resultado = valor * 1760
            resultado = round(resultado, val_round)
            return(f'{resultado} Jardas').replace('.', ',')
        elif unidade_destino == 'in':
            resultado = valor * 63360
            resultado = round(resultado, val_round)
            return(f'{resultado} Polegadas').replace('.', ',')
        elif unidade_destino == 'ft':
            resultado = valor * 5280
            resultado = round(resultado, val_round)
            return(f'{resultado} Pés').replace('.', ',') 
        
    
    if unidade_origem == 'jd':
        if unidade_destino == 'km':
            resultado = valor * 0.000914
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilômetros').replace('.', ',')
        elif unidade_destino == 'm':
            resultado = valor * 0.914
            resultado  = round(resultado, val_round)
            return(f'{resultado} Metros').replace('.', ',')
        elif unidade_destino == 'cm': 
            resultado = valor * 91.44
            resultado = round(resultado, val_round)
            return(f'{resultado} Centímetros').replace('.', ',')
        elif unidade_destino == 'mm':
            resultado = valor * 914.4
            resultado = round(resultado, val_round)
            return(f'{resultado} Milímetro').replace('.', ',')
        elif unidade_destino == 'mi':
            resultado = valor * 0.000568
            resultado = round(resultado, val_round)
            return(f'{resultado} Milhas').replace('.', ',')
        elif unidade_destino == 'jd':
            valor = round(valor, val_round)
            return(f'{valor} Jardas').replace('.', ',')
        elif unidade_destino == 'in':
            resultado = valor * 36
            resultado = round(resultado, val_round)
            return(f'{resultado} Polegadas').replace('.', ',')
        elif unidade_destino == 'ft':
            resultado = valor * 3
            resultado = round(resultado, val_round)
            return(f'{resultado} Pés').replace('.', ',')
        
    if unidade_origem == 'in':
        if unidade_destino == 'km':
            resultado = valor * 0.0000254
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilômetros').replace('.', ',')
        elif unidade_destino == 'm':
            resultado = valor * 0.0254
            resultado = round(resultado, val_round)
            return(f'{resultado} Metros').replace('.', ',')
        elif unidade_destino == 'cm': 
            resultado = valor * 2.54
            resultado = round(resultado, val_round)
            return(f'{resultado} Centímetros').replace('.', ',')
        elif unidade_destino == 'mm':
            resultado = valor * 25.4
            resultado = round(resultado, val_round)
            return(f'{resultado} Milímetro').replace('.', ',')
        elif unidade_destino == 'mi':
            resultado = valor * 0.0000158
            resultado = round(resultado, val_round)
            return(f'{resultado} Milhas').replace('.', ',')
        elif unidade_destino == 'jd':
            resultado = valor * 0.0278
            resultado = round(resultado, val_round)
            return(f'{resultado} Jardas').replace('.', ',')
        elif unidade_destino == 'in':
            valor = round(valor, val_round)
            return(f'{valor} Polegadas').replace('.', ',')
        elif unidade_destino == 'ft':
            resultado = valor * 0.0833
            resultado = round(resultado, val_round)
            return(f'{resultado} Pés').replace('.', ',') 
        
    if unidade_origem == 'ft':
        if unidade_destino == 'km':
            resultado = valor * 0.0003054
            resultado = round(resultado, val_round)
            return(f'{resultado} Quilômetros').replace('.', ',')
        elif unidade_destino == 'm':
            resultado = valor * 0.305
            resultado = round(resultado, val_round)
            return(f'{resultado} Metros').replace('.', ',')
        elif unidade_destino == 'cm': 
            resultado = valor * 30.48
            resultado = round(resultado, val_round)
            return(f'{resultado} Centímetros').replace('.', ',')
        elif unidade_destino == 'mm':
            resultado = valor * 304.8
            resultado = round(resultado, val_round)
            return(f'{resultado} Milímetro').replace('.', ',')
        elif unidade_destino == 'mi':
            resultado = valor * 0.000189
            resultado = round(resultado, val_round)
            return(f'{resultado} Milhas').replace('.', ',')
        elif unidade_destino == 'jd':
            resultado = valor * 0.333
            resultado = round(resultado, val_round)
            return(f'{resultado} Jardas').replace('.', ',')
        elif unidade_destino == 'in':
            resultado = valor * 12
            resultado = round(resultado, val_round)
            return(f'{resultado} Polegadas').replace('.', ',')
        elif unidade_destino == 'ft':
            valor = round(valor, val_round)
            return(f'{valor} Pés').replace('.', ',') 