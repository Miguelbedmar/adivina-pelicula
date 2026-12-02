import os.path
from typing import Union
from PIL import Image
import customtkinter as ctk

class GameView(ctk.CTkFrame):

    def __init__(self, parent:Union[ ctk.CTk,ctk.CTkFrame ],controller,**kwargs):
        super().__init__(parent,**kwargs)
        ruta_directorio_imagen = os.path.dirname(os.path.abspath(__file__))
        ruta_imagen = os.path.normpath(os.path.join(ruta_directorio_imagen, "..", "..", "assets"))
        ruta_imagen_defecto = os.path.join(ruta_imagen, "pista-juego-pelicula.png")



        self._set_appearance_mode("dark")

        self.font_categoria=ctk.CTkFont(family="Boldonse",size=23,weight="normal")

        self.controller = controller
        self.contador_pistas = 0

        self.grid_rowconfigure(0,weight=0)
        self.grid_rowconfigure(1,weight=1)

        self.grid_columnconfigure(0,weight=1)
        self.grid_columnconfigure(1,weight=1)
        self.nombre = "Invitado"
        self.cabecera_frame()
        self.nombre = self.asignar_nombre()
        print("[asignado]", self.nombre)
        if os.path.exists(ruta_imagen_defecto):
            self.cargar_imagen(ruta_imagen_defecto)

            #self.label_fondo = ctk.CTkLabel(self, image=self.imagen_pista_ref, text="")
            #self.label_fondo.grid(row=0,column=0,pady=20)


    def cabecera_frame(self):
        """"Comprobamos si existe un elemento duplicado y destruimos tanto el elemento como los widgets adjunto."""
        if hasattr(self,"header_frame"):
            self.header_frame.destroy()


        self.header_frame=ctk.CTkFrame(self, height=60)

        self.header_frame.grid(row=0,column=0,columnspan=2,padx=10,pady=(10,5),sticky="ew") # Disposicion  del CTKFrame
        self.header_frame.grid_propagate(False)

        self.header_frame.grid_columnconfigure(0,weight=1)
        self.header_frame.grid_columnconfigure(1,weight=1)
        self.header_frame.grid_columnconfigure(2,weight=0)
        self.header_frame.grid_rowconfigure(0,weight=1)


        self.lbl_categoria_etiqueta = ctk.CTkLabel(self.header_frame,
                                                   text="Tipo: PELICULAS",
                                                   font=self.font_categoria,
                                                   text_color="#0580a6")

        self.lbl_categoria_etiqueta.grid(row=0,column=1,padx=20,sticky="w")

        self.lbl_puntos=ctk.CTkLabel(
            self.header_frame,
            text="PUNTOS : 30",
            font=self.font_categoria,
            text_color="#0580a6"
        )
        self.lbl_puntos.grid(row=0,column=2,padx=20,sticky="e")

        self.btn_historial= ctk.CTkButton(
        self.header_frame,
            text="VER HISTORIAL",
            font=self.font_categoria,
            width=120
        )

        self.btn_historial.grid(row=0,column=3,padx=20,sticky="e")

        self.lbl_jugador = ctk.CTkLabel(
            self.header_frame,
            text="Jugador : Invitado",
            font=self.font_categoria,
            text_color="#0580a6"
        )
        self.lbl_jugador.grid(row=0,column=4,padx=20,sticky="w")

    def panel_izquierdo_fram(self):
        """CONTRUIMOS UN CONTENEDOR DESTINADO A LA IMAGEN """
        if hasattr(self,"panel_izquierdo"):
            self.panel_izquierdo.destroy()

        self.panel_izquierdo = ctk.CTkFrame(self)
        self.panel_izquierdo.grid(row=1,column=0,padx=(10,5),pady=(10,5),sticky="ew")

        self.lbl_imagen=ctk.CTkLabel(self.panel_izquierdo,text="")
        self.lbl_imagen.grid(row=0,column=0,pady=20
                             )
    def panel_derecho(self):
        pass
    def cargar_imagen(self,ruta_imagen:str,tamanio:tuple[int,int]=(290,410))->ctk.CTkImage:

            imagen_cargada=Image.open(ruta_imagen)
            return ctk.CTkImage(light_image=imagen_cargada,dark_image=imagen_cargada,size=tamanio)



    def boton_pista(self,controlador_boton_pista:bool=True):
        estado_boton="disable" if controlador_boton_pista else "normal"
        self.btn_solicitar_pista.configure(state=estado_boton)


    def nombre_jugador(self,nombre:str="Invitado")->str:
            dialogo_jugador=ctk.CTkInputDialog(
                text="Introduce tu nombre ",
                title="Nuevo jugador"
            )
            nombre_jugador=dialogo_jugador.get_input()
            return nombre_jugador.strip() if nombre_jugador  and nombre_jugador.strip() else "Invitado"
    def actualizar_nombre_jugador(self,):
        self.lbl_jugador.configure(text=f"{self.nombre}")

    def asignar_nombre(self):
        self.nombre=self.nombre_jugador(nombre=self.nombre)
        self.actualizar_nombre_jugador()
        print(f"[asignado] {self.nombre}")
    def set_controller(self,controller):
        pass

    def actualizar_puntos(self,puntos:int):
        pass

    def agregar_pistas(self,texto:str):
        pass

    def actualizar_imagen(self,ruta_imagen):
        pass

    def obtenter_intento(self)->str:
        pass

    def monstrar_mensaje(self,texto:str,color:str):
        pass

    def reiniciar_tablero(self):
        pass
