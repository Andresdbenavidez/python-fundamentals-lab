#Normalizador de categorías:
# Recibe cadenas desordenadas como " coMida rÁpiDa " y se devuelven limpiuas: minúsculas, sin espacios al inicio/final y con un solo espacio entre palabras.

raw_category = input("Enter a category: ")
clean_category = " ".join(raw_category.lower().split())

print(f"Original: [{raw_category}]")
print(f"Clean:    [{clean_category}]")