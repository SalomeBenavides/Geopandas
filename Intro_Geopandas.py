import geopandas as gpd 
import matplotlib as plt
import matplotlib.pyplot as plt 

from cargar_archivo import cargar_archivo

from mostrar_info import mostrar_info

from mostrar_mapa import mostrar_mapa 

from mostrar_datos import mostrar_datos

my_gdf = cargar_archivo ("barriolegalizado.json")


#Mostrar informacion del GeodataFrame 
mostrar_info(my_gdf)


#Crear una funcion para que nos muestre el mapa de la geoserie del geodataframe
mostrar_mapa(my_gdf)

#Trabajar con datos  del geodataframe
mostrar_datos(my_gdf)