import requests

def get_pokeData(pokemon):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print("No se encontró ese Pokémon ")
        return None

def get_pokeInfo(data):
    name = data["name"]
    height = data["height"]
    weight = data["weight"]
    types = [t["type"]["name"] for t in data["types"]]
    print(f"\n___Información___ de: {name}")
    print(f"Altura: {height}")
    print(f"Peso: {weight}")
    print(f"Tipos: {', '.join(types)}")

def main():
    print("Bienbenidos a la POKEDEX en Python!")
    pokemon = input("Ingresa tu Pokémon Favorito o su Numero: ")
    data = get_pokeData(pokemon)
    if data:
        get_pokeInfo(data)

if __name__ == "__main__":
    main()