# 1. Limpia espacios externos (.strip()) y separa el texto por el guion "-" (.split("-"))
# 2. Guarda cada parte convertida a entero (int) en: year, month, day
# 3. Crea una variable booleana is_valid que sea True solo si:
#    - month está entre 1 y 12
#    - day está entre 1 y 31
#    - year es mayor a 1900 (o el rango que definas)
# 4. Imprime year, month, day y si la fecha es válida o inválida

raw_date = input("Enter a date (YYYY-MM-DD): ")

date_list = raw_date.strip().split("-")

if len(date_list) != 3:
    print("Invalid format. Use YYYY-MM-DD")
else:
    year_str, month_str, day_str = date_list

    year = int(year_str)
    month = int(month_str)
    day = int(day_str)

    year_bool = year > 1900
    month_bool = 1 <= month <=12
    day_bool = 1 <= day <= 31

    is_valid = year_bool and month_bool and day_bool

    if is_valid:
        print(f"\nValid date -> Year is {year} | Month is {month} | Day is {day}")
    else:
        print(f"\nInvalid date -> Year is {year} | Month is {month} | Day is {day}")



