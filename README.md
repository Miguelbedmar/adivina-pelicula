# adivina-pelicula

Este proyecto ha sido realizado por Miguel Bedmar alumno de segundo de DAM.

# ➡ Descripcion

El juego lee un fichero CSV que contiene aproximadamente 40 peliculas incluyendo  titulo ,tipo , genero ,año de extreno ,genero y cuatro pistas que facilitaran el juego  unicamente si se solicita.

La interfaz  del videojuego utiliza CustomTkinter como principal.

# 🏗 Estructura del proyecto

````
adivina-pelicula/
├── assets/
│   ├── Boldonse-Regular.ttf
│   ├── Fondo-juego-pelicula.avif
│   ├── pista-juego-pelicula.png
│   └── Shojumaru-Regular.ttf
├── data/
│   └── peliculas_adivinanza.csv
├── src/
│   ├── controller/
│   │   ├── __init__.py
│   │   └── game_logic.py
│   ├── model/
│   │   ├── __init__.py
│   │   ├── game_model.py
│   │   └── models.py
│   ├── view/
│   │   ├── __init__.py
│   │   ├── app.py
│   │   ├── game_view.py
│   │   └── scores_vie.py
│   ├── __init__.py
│   ├── config.py
│   └── database.py
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
````

# 📽 CSV Peliculas

Para la exposicion de preguntas se  creo un fichero csv que contenia las sigueientes columnas :

````
| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| **`titulo`** | `Texto` | Nombre oficial de la película que el jugador debe adivinar. |
| **`tipo`** | `Texto` | Categoría del contenido (actualmente `Película` en todos los registros). |
| **`genero`** | `Texto` | Género o combinación de géneros cinematográficos (ej. *Ciencia ficción / Acción*). |
| **`anio`** | `Entero` | Año de estreno en cines (`1960` – `2019`). |
| **`pista_1`** | `Texto` | **Nivel 1:** Curiosidades, premios o datos de producción. |
| **`pista_2`** | `Texto` | **Nivel 2:** Ambientación, contexto o detalles secundarios de la trama. |
| **`pista_3`** | `Texto` | **Nivel 3:** Sinopsis del conflicto principal sin revelar nombres clave. |
| **`pista_4`** | `Texto` | **Nivel 4:** Pista directa con reparto, dirección o personajes protagonistas. |
````

# 👩💻 Tecnologias

* Git
* Github
* CustomTkinter
* Pillow
* Path
* Python
* Pycharm
