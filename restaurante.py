# NOMBRE: Johan sebastian alvarez palacio 
#grupo: 213022_881
#programa: ingenieria electrica
#codigo fuente: autoria propia
def calcular_precio_final(producto,categoria_objetivo,umbral_precio):
    nombre=producto[0]
    categoria=producto[1]
    precio_base=producto[2]
    if categoria.lower()== categoria_objetivo.lower() and precio_base>umbral_precio:
        descuento=precio_base*0.15
        precio_final=precio_base-descuento
    else:
        precio_final=precio_base
    return precio_final
def main():
    menu=[
        ["Hamburgresa Premium","Comida Rápida",25000],
        ["papas Fritas","Comida Rápida",8000],
        ["Pizza grande","Comida Rápida",20000],
        ["jugo Natural","Bebidas",6000],
        ["Lasagna Boloñesa","Comida Rápida",28000],
        ["Brawnie con Helado","Postres",12000],
        ["Perro Caliente","Comida Rápida",10000],
        ["Gaseosa Personal","Bebidas",4000]
    ]
    categoria_promocion="Comida Rápida"
    umbral_precio_minimo=15000
    print("-"*65)
    print("     INFORME DE GESTION DE PRECIOS Y PROMOCIONES")
    print("-"*65)
    print(f"promocion activa: 15% de descuento en '{categoria_promocion}' con precio mayor de ${umbral_precio_minimo}")
    print("-"*65)

    for producto in menu:
        nombre_producto=producto[0]
        categoria_producto=producto[1]
        precio_base=producto[2]
        precio_f= calcular_precio_final(producto,categoria_promocion,umbral_precio_minimo)
        print(f"{nombre_producto:<25}| {categoria_producto:<25}| ${precio_base:<8,} | ${int(precio_f):<8,}")
    print("-"*65)
if __name__ == "__main__":
    main()