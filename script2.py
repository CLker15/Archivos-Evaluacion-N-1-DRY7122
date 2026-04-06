print("Por favor, ingrese la siguiente informacion:")

nombre = input("nombre: ")
apellido = input("apellido: ")
codigo_seccion = input("codigo-seccion (ej. SDNNFV_001D): ")
sede = input("sede: ")

print("\n" + "=" * 35)
print("       INFORMACION ACEPTADA")
print("=" * 35)
print(f"Nombre completo : {nombre} {apellido}")
print(f"Sección         : {codigo_seccion}")
print(f"Sede            : {sede}")
print("=" * 35)
