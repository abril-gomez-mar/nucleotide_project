# Hardcoded sequence.
dna_sequence = " atg cga tta "

# Limpieza. Suprime los espacios en blanco y convierte a mayúsculas.
dna_sequence = dna_sequence.strip()
dna_sequence = dna_sequence.replace(" ", "")
dna_sequence = dna_sequence.upper()

# Conteos por cada nucleótido.
count_a = dna_sequence.count('A')
count_t = dna_sequence.count('T')
count_g = dna_sequence.count('G')
count_c = dna_sequence.count('C')
 

# Longitud de la cadena.
length = len(dna_sequence)

# Output: conteos por nucleótido. También se imprime la longitud de la cadena.
print(f'A = {count_a}')
print(f'G = {count_g}')
print(f'C = {count_c}')
print(f'T = {count_t}')
print(f"Longitud de la cadena:{length}")

# Validación para comprobar que no hay caracteres inapropiados en dna_sequence. 
caracteres_validos = ['A', 'T', 'G', 'C']
for char in dna_sequence:
    if char not in caracteres_validos:
        print(f"Precaución. Hay un carácter inválido: {char}")