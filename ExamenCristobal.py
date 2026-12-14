titulo = input("Ingrese el titulo del album").lower()
artista =input("Ingrese el nombre del artista o banda").lower()
genero = input("Ingrese el genero musical del album").lower()
año_lanzamiento = input("Ingrese el año de lanzamiento")
sello_discografico = ("Ingrese el sello discografico que publico el album")
es_nacional = ("Ingrese si el album es de produccion nacional")
precio = input("Precio de venta de album en pesos ")
copias = input("Cantidad de copias disponibles para venta")







albumes = {
    'AL001': ['Tierra y mar','Los porteños','rock',2018,'SonidoSur',True],
    'AL002':['Noche eterna','Dark Room','metal',2020,'NightLabel',False],
    'AL003':['Pop hits 2022','Varios','pop',2022,'GlobalBeats',False],
    'AL004':['Alma latina','C.Reyes','salsa',2019,'RitmoVivo',True],
    'AL005':['jazz en casa','The blue trio','jazz',2021,'BlueNote',False],
    'AL006':['Electronica 5.0','DJ Phantom','Eletrocnica',2023,'WaveSound',False]
}


catalogo = {
    'AL001': [9990, 8],
    'AL002': [11990, 0],
    'AL003': [7990, 15],
    'AL004': [9990, 4],
    'AL005': [13990, 2],
    'AL006': [8990, 2],

}


def leer_opcion():
    print("---MENU PRINCIPAL---")
    print("1.Copias por genero")
    print("2.Busqueda de albumes por rango de precio")
    print("3.Actualizar precio de album")
    print("4.Agregar album")
    print("5.Eliminar album")
    print("6.Salir")




genero = ("Rock","Metal","pop","salsa","jazz","eletrocnica")

def copias_genero(albumes,catalogo,genero):
    if "genero" == 



def busqueda_precio(albumes,catalogo,p_min,p_max):






def buscar_codigo(diccionario,codigo):





titulo =  input("Ingrese el titulo del album").lower()
artista = input("Ingrese el nombre del artista o banda").lower()
genero =  input("Ingrese el genero musical del album").lower()
año_lanzamiento = input("Ingrese el año de lanzamiento")
sello_discografico = ("Ingrese el sello discografico que publico el album")
es_nacional = ("Ingrese si el album es de produccion nacional")
precio = input("Precio de venta de album en pesos ")
copias = input("Cantidad de copias disponibles para venta")





def eliminar_album(albumes,catalogo,codigo):
