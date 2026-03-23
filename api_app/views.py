import requests
from django.shortcuts import render

def consultar_api(request):
    data = None
    codigo = None
    mensaje = ""

    if request.method == "POST":
        nombre = request.POST.get("nombre")

        try:
            url = f"https://pokeapi.co/api/v2/pokemon/{nombre.lower()}"
            response = requests.get(url)

            codigo = response.status_code

            if codigo == 200:
                data = response.json()
                mensaje = "Consulta exitosa "

            elif codigo == 404:
                mensaje = "Pokémon no encontrado "

            elif codigo == 500:
                mensaje = "Error en el servidor "

            elif codigo == 401 or codigo == 403:
                mensaje = "Acceso no autorizado "

            else:
                mensaje = "Error desconocido"

        except requests.exceptions.RequestException:
            mensaje = "Error de conexión con la API"

    return render(request, "api_app/index.html", {
        "data": data,
        "codigo": codigo,
        "mensaje": mensaje
    })