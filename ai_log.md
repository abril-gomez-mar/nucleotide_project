## Interacción 1
Modo: ASK
Pregunta: ¿Hay algo incorrecto o inconsistente en este código?
Aprendí: Para calcular la longitud de la cadena, puedo usar el método len(), que estima el número de caracteres del string. Sin embargo, para lograrlo tendría que primero remover los espacios en blanco dentro de la cadena.

## Interacción 2
Modo: ASK
Pregunta: ¿Cómo puedo quitar los espacios en blanco dentro de la cadena? 
Aprendí: Puedo usar el método .replace() para prescindir de los espacios en blanco. Como primer parámetro, colocaré " "; el otro parámetro será "". Dado que esta solución removerá cualquier espacio en blanco, puedo usarla en vez de primero emplear la función .strip(), que solo eliminaba los espacios al comienzo y al final del string.

## Interacción 3
Modo: ASK
Pregunta: ¿Cómo puedo validar si la secuencia contiene caracteres distintos de A, T, G o C?
Aprendí: Puedo crear una lista para almacenar los caracteres válidos. Luego, puedo hacer un ciclo for para comparar cada una de dichas letras con los componentes del string de los dna_sequence. Si en esta última variable hay un caracter que no esté en la lista, se imprime una advertencia y se indica cuál fue la letra anómala. Entonces, implementé esta solución:

```python

caracteres_validos = ['A', 'T', 'G', 'C']
for char in dna_sequence:
    if char not in caracteres_validos:
        print(f"Precaución. Hay un carácter inválido: {char}")
```

<br>

## Interacción GC-1
Modo: ASK
Pregunta: ¿Qué ocurre si la longitud de la cadena es 0?
Aprendí: El programa mostraría un error o "None", puesto que se intentaría tomar el 0 como divisor. Una forma de solucionar este problema es usar if para que el contenido de GC solo se calcule si la longitud de la cadena es mayor que 0. También puede emplearse un else, que solo se ejecutaría si la longitud fuera nula, para advertirle al usuario que revise la cadena que introdujo. Esta fue la solución que se implementó:

```python
if length > 0:
 gc_content = (count_g + count_c) / length * 100

 # Output. Solo se muestra el resultado si se cumplió esta condición: longitud > 0.
 print(f'Contenido de GC: {gc_content:.2f}%')

else:
 print(f'Revise la secuencia, ya que su longitud es cero y no puede estimarse el contenido de GC.')
```

