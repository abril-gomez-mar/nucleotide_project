## Interacción 1
Modo: ASK
Pregunta: ¿Hay algo incorrecto o inconsistente en este código?
Aprendí: Para calcular la longitud de la cadena, puedo usar el método len(), que estima el número de caracteres del string. Sin embargo, para lograrlo tendría que primero remover los espacios en blanco dentro de la cadena.

## Interacción 2
Modo: ASK
Pregunta: ¿Cómo puedo quitar los espacios en blanco dentro de la cadena?
Aprendí: Puedo usar el método .replace() para prescindir de los espacios en blanco. Como primer parámetro, colocaré " "; el otro parámetro será "". 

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

📓 Registro en ai_log.md
Registra solo interacciones relevantes.

Ejemplo:

## Interacción GC-1
Modo: ASK
Pregunta: ¿Cómo formateo un float a 2 decimales en una f-string?
Aprendí: Se usa {variable:.2f}