
def mostrar_datos(gdf, localidad = None):

    columnas= ["NOMBRE","CODIGO_LOCALIDAD"]

    
    if localidad:
        datos_filtrados = gdf[gdf["CODIGO_LOCALIDAD"] == localidad]
        
        nombre_archivo = f"barrios_localidad_{localidad}.csv"
        datos_filtrados[columnas].to_csv(nombre_archivo, index=False)
        print(f"Archivo generado: {nombre_archivo}")

    else:
        nombre_archivo = "todos_los_barrios.csv"
        gdf[columnas].to_csv(nombre_archivo, index=False)
        print(f"Archivo generado con TODOS los datos: {nombre_archivo}")


#Si el usuario indica el nombre de la localidad cuando llama la funcion se debe generar un archivo CVS 
#Con los barrios de solo la localidad definida 
#Si no se especifica la localidad se genera un archivo CSV con todas las localidades 
