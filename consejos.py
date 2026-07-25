import requests

def main():
    get_consejo()

def get_data(consejo):
    url = f"https://api.adviceslip.com/advice/{consejo}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Hubo un ERROR: {e}")
        return None
    
        
def get_consejo():
    consejo = input("¡Teng'224'! consejos par ti ¿Cual quieres ver?: ")
    data = get_data(consejo)

    if "slip" in data:
        slip = data["slip"]
        valor = slip["id"]
        respuesta = slip["advice"]
        print(f"De mi Para ti: Consejo # {valor}, {respuesta}")
    else:
        print("No se pudo obtener el consejo")
        print("Ingresa un número entre 1 y 224")


main()
