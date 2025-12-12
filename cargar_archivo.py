import geopandas as gpd

def cargar_archivo(Nombre_archivo):

    gdf = gpd.read_file(Nombre_archivo)

    return gdf 