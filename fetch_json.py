import requests

def get_json(url: str) -> str:
    #Hace un GET a la URL y del JSON
    try:
        response = requests.get(url, timeout=10)        
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f'Error obteniendo datos: {e}')
        return None
    except Exception as err:
        print(f'Error inesperado... {err}')
        return None


