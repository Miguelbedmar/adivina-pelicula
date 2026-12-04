import os.path
from typing import Union
from PIL import Image
import customtkinter as ctk


class GameView(ctk.CTkFrame):

    def __init__(self, parent: Union[ctk.CTk, ctk.CTkFrame], controller, **kwargs):
        super().__init__(parent, **kwargs)  # Declaracion de parametros del padre
        # Obtenemos la ruta de la imagen
        ruta_directorio_imagen = os.path.dirname(os.path.abspath(__file__))
        ruta_imagen = os.path.normpath(os.path.join(ruta_directorio_imagen, "..", "..", "assets"))
        self.ruta_imagen_defecto = os.path.join(ruta_imagen, "Fondo-juego-pelicula.avif")

        """CONFIGURACION DEL CTKFRAME INICIAL """
        ctk.set_appearance_mode("dark")

        self.font_categoria = ctk.CTkFont(family="Boldonse", size=23, weight="normal")

        self.controller = controller
        self.contador_pistas = 0

        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.nombre = "Invitado"
        self.cabecera_frame()
        if os.path.exists(self.ruta_imagen_defecto):
            self.cargar_imagen(self.ruta_imagen_defecto)


        self.panel_izquierdo_fram()
        self.panel_derecho_fram()

    def cabecera_frame(self):
        """"Comprobamos si existe un elemento duplicado y destruimos tanto el elemento como los widgets adjunto."""
        if hasattr(self, "header_frame"):
            self.header_frame.destroy()

        self.header_frame = ctk.CTkFrame(self, height=60)

        self.header_frame.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 5),
                               sticky="ew")  # Disposicion  del CTKFrame
        self.header_frame.grid_propagate(False)

        self.header_frame.grid_columnconfigure(0, weight=1)
        self.header_frame.grid_columnconfigure(1, weight=1)
        self.header_frame.grid_columnconfigure(2, weight=0)
        self.header_frame.grid_columnconfigure(3, weight=1)

        self.header_frame.grid_rowconfigure(0, weight=1)

        self.lbl_categoria_etiqueta = ctk.CTkLabel(self.header_frame,
                                                   text="TIPO :"
                                                        " PELICULAS",
                                                   font=self.font_categoria,
                                                   text_color="#0580a6")

        self.lbl_categoria_etiqueta.grid(row=0, column=1, padx=20, sticky="w")

        self.lbl_puntos = ctk.CTkLabel(
            self.header_frame,
            text="PUNTOS : 30",
            font=self.font_categoria,
            text_color="#0580a6"
        )
        self.lbl_puntos.grid(row=0, column=2, padx=20, sticky="e")

        self.btn_historial = ctk.CTkButton(
            self.header_frame,
            text="VER HISTORIAL",
            font=self.font_categoria,
            width=120,
            command=lambda:self.controller.mostrar_vista("ScoresView")
        )

        self.btn_historial.grid(row=0, column=3, padx=20, sticky="e")

        self.lbl_jugador = ctk.CTkLabel(
            self.header_frame,
            text="Jugador : Invitado",
            font=self.font_categoria,
            text_color="#0580a6"
        )
        self.lbl_jugador.grid(row=0, column=4, padx=20, sticky="w")

    def panel_izquierdo_fram(self):
        """CONTRUIMOS UN CONTENEDOR DESTINADO A LA IMAGEN """
        if hasattr(self, "panel_izquierdo"):
            self.panel_izquierdo.destroy()

        self.panel_izquierdo = ctk.CTkFrame(self)
        self.panel_izquierdo.grid(row=1, column=0, padx=(10, 5), pady=(5,10), sticky="ew")
        self.panel_izquierdo.grid_rowconfigure(0, weight=1)
        self.panel_izquierdo.grid_columnconfigure(0, weight=1)
        self.lbl_imagen = ctk.CTkLabel(self.panel_izquierdo, text="")
        self.lbl_imagen.grid(row=0, column=0, pady=20
                             )

    def panel_derecho_fram(self):

        if hasattr(self, "panel_derecho"):
            self.panel_derecho.destroy()
        # Configuracion del frame panel derecho
        self.panel_derecho = ctk.CTkFrame(self)
        self.panel_derecho.grid(row=1, column=1, padx=(10, 5), pady=(5, 10), sticky="nsew")

        # dispocision de grid
        self.panel_derecho.grid_rowconfigure(0, weight=1)
        self.panel_derecho.grid_rowconfigure(1, weight=0)

        self.panel_derecho.grid_columnconfigure(0, weight=1)
        ##
        # apartir de esta instancia se divide en pequeños bloques  bloque uno lista de pista y bloque dos controles del juego
        # ##

        self.frame_pista = ctk.CTkScrollableFrame(  # Bloque pista
            self.panel_derecho,
            label_text="PISTA",
            label_font=self.font_categoria

        )
        self.frame_pista.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="nsew")

        # Bloque controles

        self.frame_controles = ctk.CTkFrame(self.panel_derecho, fg_color="transparent")
        self.frame_controles.grid(row=1, column=0, padx=10, pady=(5, 10), sticky="ew")
        self.frame_controles.grid_columnconfigure(0, weight=1)

        # Input usuario
        self.entrada_respuesta = ctk.CTkEntry(
            self.frame_controles,
            placeholder_text="Introduce el nombre de pelicula o serie",
            height=40
        )

        self.entrada_respuesta.grid(row=0, column=0, sticky="ew", pady=(0, 5))

        self.lbl_mensaje = ctk.CTkLabel(
            self.frame_controles, text=""
        )
        self.lbl_mensaje.grid(row=1, column=0, sticky="ew", pady=(0, 5))

        self.frame_botones = ctk.CTkFrame(self.frame_controles, fg_color="transparent")
        self.frame_botones.grid(row=2, column=0, sticky="ew")
        self.frame_botones.grid_columnconfigure((0, 1), weight=1)

        self.btn_pedir_pista = ctk.CTkButton(
            self.frame_botones,
            text="PEDIR PISTA",
            font=self.font_categoria,
        )

        self.btn_pedir_pista.grid(row=0, column=0, padx=(0, 5), sticky="ew")

        self.btn_comprobar = ctk.CTkButton(
            self.frame_botones,
            text="ADIVINAR",
            font=self.font_categoria,
        )
        self.btn_comprobar.grid(row=0, column=1, padx=(5, 0), sticky="ew")

    ##
    # METODOS AUXILIARES  Y CONECTORES DE CONTROLADOR.
    # ##
    def cargar_imagen(self, ruta_imagen: str, tamanio: tuple[int, int] = (500, 600)) -> ctk.CTkImage:

        imagen_cargada = Image.open(ruta_imagen)
        return ctk.CTkImage(light_image=imagen_cargada, dark_image=imagen_cargada, size=tamanio)

    def boton_pista(self, controlador_boton_pista: bool = True):
        estado_boton = "disable" if controlador_boton_pista else "normal"
        self.btn_pedir_pista.configure(state=estado_boton)

    def nombre_jugador(self, nombre: str = "Invitado") -> str:
        dialogo_jugador = ctk.CTkInputDialog(
            text="Introduce tu nombre ",
            title="Nuevo jugador"
        )
        nombre_jugador = dialogo_jugador.get_input()
        return nombre_jugador.strip() if nombre_jugador and nombre_jugador.strip() else "Invitado"

    def actualizar_nombre_jugador(self, ):
        self.lbl_jugador.configure(text=f"{self.nombre}")

    def asignar_nombre(self):
        self.nombre = self.nombre_jugador(nombre=self.nombre)
        self.actualizar_nombre_jugador()
        return self.nombre

    def set_controller(self, controller):
        self.controller = controller
        if self.controller:
            self.btn_pedir_pista.configure(command=self.controller.pedir_pista)
            self.btn_comprobar.configure(command=self.controller.comprobar_respuesta)
            self.btn_historial.configure(command=self.controller.historial_pista)
            self.entrada_respuesta.bind("<Return>", lambda event: self.controller.comprobar_respuesta())

    def actualizar_puntos(self, puntos: int):
        self.lbl_puntos.configure(text=f"PUNTOS : {puntos}")

    def agregar_pistas(self, texto: str):
        self.contador_pistas += 1
        lbl_pistas = ctk.CTkLabel(
            self.frame_pista,
            text=f"{self.contador_pistas}.{texto}",
            font=self.font_categoria,
            anchor="w",
            justify="left",
            wraplength=350
        )
        lbl_pistas.pack(fill="x", padx=10, pady=6)

    def actualizar_imagen(self, ruta_imagen):
        if os.path.exists(ruta_imagen):
            self.imagen_actual = self.cargar_imagen(ruta_imagen)
            self.lbl_imagen.configure(image=self.imagen_actual)

    def obtenter_intento(self) -> str:
        return self.entrada_respuesta.get().strip()

    def monstrar_mensaje(self, texto: str, color: str):
        self.lbl_mensaje.configure(text=texto, text_color=color)

    def reiniciar_tablero(self):
        self.contador_pistas = 0
        for elemento in self.frame_pista.winfo_children():
            elemento.destroy()
        self.entrada_respuesta.delete(0, "end")
        self.lbl_mensaje.configure(text="")
        self.boton_pista(False)
        if os.path.exists(self.ruta_imagen_defecto):
            self.actualizar_imagen(self.ruta_imagen_defecto)

    def mostrar_mensaje(self, texto: str, color: str = "white"):
        self.lbl_mensaje.configure(text=texto, text_color=color)