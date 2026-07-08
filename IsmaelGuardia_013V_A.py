# examen ismael guardia celis

# sort

def menu_opciones():
    while True:
        try:
    
            print("*** MENU PRINCIPAL ***")
            print("1.- Stock Marca")
            print("2.- Busqueda por precio")
            print("3.- Actualizar precio")
            print("4.- Salir")

            op = int(input("Ingrese una opción: "))

            if op > 0 and op < 5:
                return op
            else:
                print("Ingrese una opción correcta! ")
                
        except ValueError:
            print("Ingrese una opción correcta! ")

def stock_marca(marca,dicProductos,dicStock):
    acum = 0
    marca = marca.upper()

    for codigo, atributos_productos in dicProductos.items():
        if marca == atributos_productos[0].upper():
            atributos_stock = dicStock[codigo]
            acum += atributos_stock[1]

    print(f"El stock es: {acum}")

def busqueda_precio(p_min,p_max,dicStock,dicProductos):
    lista_pc = []

    for codigo, atributos_stock in dicStock.items():
        if p_min <= atributos_stock[0] and p_max >= atributos_stock[0] and atributos_stock[1] != 0:
            atributos_productos = dicProductos[codigo]

            lista_pc.append(f"{atributos_productos[0]} -- {codigo}")
    
    if len(lista_pc) == 0:
        print("No hay notebooks en ese rango de precios.")
    else:
        lista_pc.sort()

        for notebooks in lista_pc:
            print(notebooks)
         
def actualizar_precio(modelo,p,dicStock):
    modelo = modelo.upper()

    if p >= 0:
        for codigo, atributos_stock in dicStock.items():
            if modelo == codigo:
                atributos_stock[0] = p
                return True
    return False




productos = {
    '8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
    '2175HD': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
    'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
    'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
    'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
    '123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
    '342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
    'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050']
}

stock = {
    '8475HD': [387990,10], 
    '2175HD': [327990,4], 
    'JjfFHD': [424990,1],
    'fgdxFHD': [664990,21], 
    '123FHD': [290890,32], 
    '342FHD': [444990,7],
    'GF75HD': [749990,2], 
    'UWU131HD': [349990,1], 
    'FS1230HD': [249990,0]
}



while True:

    opcion = menu_opciones()

    if opcion == 1:
        marca_consultada = input("Ingrese marca a consultar: ")

        stock_marca(marca_consultada,productos,stock)
    elif opcion == 2:

        while True:
            try:
                precio_min = int(input("Ingrese precio minimo a buscar: "))
                precio_max = int(input("Ingrese precio maximo a buscar: "))

                if precio_min < 0 or precio_min > precio_max:
                    print("Debe ingresar valores de manera correcta! ")
                else:
                    break
            except ValueError:
                print("Solo ingresar numeros enteros! ")
        
        busqueda_precio(precio_min,precio_max,stock,productos)
    elif opcion == 3:
        while True:
            el_modelo = input("Ingrese codigo del modelo al cual desea cambiar el precio: ")
            try:
                nuevo_valor = int(input("Ingrese nuevo precio: "))
                if nuevo_valor >= 0:
                    if actualizar_precio(el_modelo,nuevo_valor,stock) == True:
                        print("Precio actualizado! ")
                    else:
                        print("El modelo no existe! ")
                else:
                    print("Ingrese un valor valido! ")    
            except ValueError:
                print("Debe ingresar un valor valido! ")

        
            while True:
                pregunta = input("Desea actualizar otro precio de notebook? (si/no): ").lower()

                if pregunta == "si":
                    break
                elif pregunta == "no":
                    break
                else:
                    print("Solo ingresar 'si' o 'no'")

            
            if pregunta == "no":
                break
    elif opcion == 4:
        print("Programa finalizado.")
        break

            
        
            
        



