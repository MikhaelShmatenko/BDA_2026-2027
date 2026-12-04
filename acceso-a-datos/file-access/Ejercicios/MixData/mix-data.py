import csv
import json
import os
import random
from faker import Faker
from faker.providers import BaseProvider
from ProductProvider import ProductProvider

""""
Crea un archivo txt llamado orders con datos aleatorios con el siguiente formato: id, cliente, encargado
Crea un archivo csv llamado order_details con datos aleatorios con el siguiente formato: id, id_order, cantidad, porducto_id
Crea un archivo json llamado products, con datos aleatorios con el siguiente formato: id, nombre, precio

Devoler por cada producto con su nombre, el numero de orders y el importe gastado por todas las orders (precio * cantidad de lineas)
"""

fake = Faker()
fake.add_provider(ProductProvider)

TXT_FILE_PATH="./acceso-a-datos/file-access/Ejercicios/MixData/orders.txt"
CSV_FILE_PATH="./acceso-a-datos/file-access/Ejercicios/MixData/order_details.csv"
JSON_FILE_PATH="./acceso-a-datos/file-access/Ejercicios/MixData/products.json"
NUMBER_OF_ORDERS=100
NUMBER_OF_PRODUCTS=100

products_data = []
for i in range(1, NUMBER_OF_PRODUCTS + 1):
    product = {
        "id": i,
        "nombre": fake.product_name(),
        "precio": random.uniform(10.00, 500.00)
    }
    products_data.append(product)

def create_txt_file(file_path, fake):
    with open(file_path, "w") as f:
        print("id, cliente, encargado", file=f)
        for i in range(1, NUMBER_OF_ORDERS + 1):
            print(f"{i}, {fake.name_male()}, {fake.name_male()}", file=f)

def create_csv_file(file_path, fake):
    pass

def create_json_file(file_path):
    with open(file_path, 'w') as f:
        json.dump(products_data, f, indent=3)


create_txt_file(TXT_FILE_PATH, fake)
create_json_file(JSON_FILE_PATH)
