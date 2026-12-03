import csv
import json
import os
from faker import Faker

""""
Crea un archivo txt llamado orders con datos aleatorios con el siguiente formato: id, cliente, encargado
Crea un archivo csv llamado order_details con datos aleatorios con el siguiente formato: id, id_order, cantidad, porducto_id
Crea un archivo json llamado products, con datos aleatorios con el siguiente formato: id, nombre, precio

Devoler por cada producto con su nombre, el numero de orders y el importe gastado por todas las orders (precio * cantidad de lineas)
"""

faker = Faker()

faker.name_male()

TXT_FILE_PATH="./acceso-a-datos/file-access/Ejercicios/orders.txt"
CSV_FILE_PATH="./acceso-a-datos/file-access/Ejercicios/order_details.csv"
JSON_FILE_PATH="./acceso-a-datos/file-access/Ejercicios/products.json"
NUMBER_OF_ORDERS=100
NUMBER_OF_PRODUCTS=100

products_data = []
for i in range(1, NUMBER_OF_PRODUCTS + 1):
    product = {
        "id": i
    }

def create_txt_file(file_path, faker):
    with open(file_path, "w") as f:
        print("id, cliente, encargado", file=f)
        for i in range(1, NUMBER_OF_ORDERS + 1):
            print(f"{i}, {faker.name_male()}, {faker.name_male()}", file=f)

def create_csv_file(file_path, faker):
    pass

def create_json_file(file_path, faker):
    pass

create_txt_file(TXT_FILE_PATH, faker)