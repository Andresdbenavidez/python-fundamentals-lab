# Limpiador de montos: Toma textos sucios como "  $1,250.50 " o " -450.00 ", quita espacios,
# signos de moneda y comas, conviértelos a float y determina con un bool si es ingreso (> 0) o gasto (< 0).


# Primero va a recibir datos por el teclado, los va a almacenar en una variable y con esos datos los va a procesar,
# eliminar espacios, signos y comas, luego los va a convertir a float y finalmente con un booleano determinara 
# y lo clasificara como gasto o ingreso

print("Enter a number")
num = input()
clean_num = num.strip().replace("$","").replace(",","").replace(" ","")
num_float = float(clean_num)

is_income = num_float > 0

if is_income:
    its = "income"
else:
    its = "expense"

print(f"Amount: {num_float} | Type: {type(num_float)} | It's an {its} | It's {bool(is_income)}")