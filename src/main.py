
from prettytable import PrettyTable
import csv

table = PrettyTable()
table.field_names = ["Nombre", "Apellido", "Matrícula", "Calificación"]
suma_calificaciones = 0
numero_filas = 0
calificaciones: list[int] = []

with open("./src/data/students.csv", newline="", encoding="utf-8") as f:
    # reader = csv.reader(f)
    reader = csv.DictReader(f)

    for fila in reader:
        suma_calificaciones = suma_calificaciones + int(fila["calificacion"])
        calificaciones.append(int(fila["calificacion"]))
        numero_filas = numero_filas + 1

        table.add_row(
            [fila["nombre"], fila["apellido"],
                fila["matricula"], fila["calificacion"]]
        )

    # print(table)
    # Muestra los primeros 5 registros
    print(table.get_string(start=0, end=5))  # type: ignore

promedio = suma_calificaciones / numero_filas

print(f"El promedio de calificación es {promedio}")
print(f"Nota mínima: ", min(calificaciones))
print(f"Nota máxima: ", max(calificaciones))
