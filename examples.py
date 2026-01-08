from analyzer import analizar_texto

texto = "Hola mundo, hola Mundo! Python es genial. Python, python?"
resultado = analizar_texto(texto)

print("Text Analysis Result\n")
print("Total words:", resultado["total_palabras"])
print("Unique words:", resultado["palabras_unicas"])
print("Most frequent word:", resultado["mas_frecuente"])
print("\nFrequencies:")
for palabra, cantidad in resultado["frecuencias"].items():
    print(f"  {palabra}: {cantidad}")
