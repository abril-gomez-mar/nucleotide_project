# Hardcoded sequence
dna_sequence = " atg cga tta "

# Limpieza de la cadena. Se eliminan todos los espacios en blanco y la cadena se convierte a mayúsculas.
dna_sequence = dna_sequence.replace(" ", "")
dna_sequence = dna_sequence.upper()

# Conteos de cada nucleótido seleccionado.
count_g = dna_sequence.count("G")
count_c = dna_sequence.count("C")

# Longitud de la cadena.
length = len(dna_sequence)

# Cálculo del contenido de GC. Solo se realiza esta operación si la longitud de la cadena es mayor que cero.
if length > 0:
 gc_content = (count_g + count_c) / length * 100

 # Output. Solo se muestra el resultado si se cumplió esta condición: longitud > 0.
 print(f'Contenido de GC: {gc_content:.2f}%')

else:
 print(f'Revise la secuencia, ya que su longitud es cero y no puede estimarse el contenido de GC.')
