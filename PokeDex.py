import flet as ft
import requests 
import base64
from urllib.request import urlopen
from PIL import Image
from io import BytesIO

def main(page):
    # Configurar la página
    page.title = "Pokédex"
    page.window.width = 350
    page.window.height = 700
    page.window.resizable = False
    page.bgcolor = "white"
    page.padding = 20
    
    # Crear un SnackBar que podremos reutilizar
    snack_bar = ft.SnackBar(content=ft.Text(""))
    page.overlay.append(snack_bar)
    
    # Contenedor principal para centrar el contenido
    main_container = ft.Column(
        [
            logo_pokedex := ft.Image(
                src="pokedex-logo.png",
                width=300,
                height=150,
                fit=ft.ImageFit.CONTAIN
            ),
            
            nombre := ft.TextField(
                label="Nombre del Pokémon",
                autofocus=True,
                width=300,
                text_align=ft.TextAlign.CENTER
            ),
            
            submit := ft.ElevatedButton(
                "Consultar",
                width=300,
                height=40
            ),
            
            pokemon_image := ft.Image(
                src="background.png",
                width=300,
                height=300,
                fit=ft.ImageFit.CONTAIN
            )
        ],
        alignment=ft.MainAxisAlignment.START,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )

    def show_snackbar_message(message, color=None):
        snack_bar.content = ft.Text(message)
        if color:
            snack_bar.bgcolor = color
        snack_bar.open = True
        page.update()

    def btn_click(e):
        if not nombre.value.strip():
            show_snackbar_message("Por favor, ingresa un nombre de Pokémon", "orange")
            return
            
        try:
            show_snackbar_message("Buscando...")
            api_url_pokemon = f'https://pokeapi.co/api/v2/pokemon/{nombre.value.lower().strip()}'
            result = requests.get(api_url_pokemon)
            
            if result.status_code == 200:
                pokemon_data = result.json()
                url_image = pokemon_data['sprites']['other']['official-artwork']['front_default']
                
                # Descargar y convertir la imagen
                im = Image.open(urlopen(url_image))
                buffer = BytesIO()
                im.save(buffer, format="PNG")
                image_base64 = base64.b64encode(buffer.getvalue()).decode()
                
                # Actualizar la imagen
                pokemon_image.src_base64 = image_base64
                pokemon_image.update()
                
                # Mensaje de éxito
                show_snackbar_message(f"¡{pokemon_data['name'].title()} encontrado!", "green")
                
            else:
                # Mostrar mensaje de error
                show_snackbar_message("Pokémon no encontrado", "red")
                # Restablecer la imagen
                pokemon_image.src = "background.png"
                pokemon_image.update()
                
        except Exception as error:
            show_snackbar_message(f"Error de conexión: {str(error)}", "red")
            # Restablecer la imagen en caso de error
            pokemon_image.src = "background.png"
            pokemon_image.update()

    submit.on_click = btn_click
    
    # Agregar el contenedor principal a la página
    page.add(main_container)

# Configuración de la aplicación
ft.app(target=main)