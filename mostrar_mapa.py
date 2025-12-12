
import matplotlib.pyplot as plt 

def mostrar_mapa(gdf):

    gdf.plot(figsize=(10, 10), 
             edgecolor='black', 
             linewidth=0.5, 
             color='lightblue' 
             )
    plt.title("Mapa de Barrios Legalizados")
    plt.xlabel("Longitud")
    plt.ylabel("Latitud")
    plt.grid(True)
    plt.show()

    return True


    