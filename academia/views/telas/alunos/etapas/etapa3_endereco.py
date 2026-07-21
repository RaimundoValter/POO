import customtkinter as ctk
from tkinter import filedialog
from PIL import Image


class Etapa3Endereco(ctk.CTkScrollableFrame):

    def __init__(self, master, dados):
        super().__init__(master, fg_color="transparent")

        self.dados = dados
        self.caminho_foto = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="Endereço e Informações Médicas",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        titulo.grid(row=0, column=0, columnspan=2, pady=(20, 30))

        # FOTO

        ctk.CTkLabel(
            self,
            text="Foto do Aluno"
        ).grid(row=1, column=0, padx=20, sticky="w")

        self.botao_foto = ctk.CTkButton(
            self,
            text="Selecionar Foto",
            command=self.selecionar_foto
        )
        self.botao_foto.grid(row=2, column=0, padx=20, pady=(5, 10), sticky="w")

        self.preview = ctk.CTkLabel(
            self,
            text="Nenhuma foto",
            width=170,
            height=170,
            fg_color="#2b2b2b",
            corner_radius=10
        )
        self.preview.grid(row=3, column=0, rowspan=2, padx=20, pady=10)

        # TIPO LOGRADOURO

        ctk.CTkLabel(
            self,
            text="Tipo de Logradouro"
        ).grid(row=1, column=1, padx=20, sticky="w")

        self.combo_tipo = ctk.CTkComboBox(
            self,
            values=[
                "Rua",
                "Avenida",
                "Outro"
            ]
        )

        self.combo_tipo.set("Rua")

        self.combo_tipo.grid(
            row=2,
            column=1,
            padx=20,
            pady=(5, 20),
            sticky="ew"
        )

        # RUA

        ctk.CTkLabel(
            self,
            text="Nome da Rua"
        ).grid(row=3, column=1, padx=20, sticky="w")

        self.entry_rua = ctk.CTkEntry(self)

        self.entry_rua.grid(
            row=4,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # NÚMERO

        ctk.CTkLabel(
            self,
            text="Número"
        ).grid(row=5, column=1, padx=20, sticky="w")

        self.entry_numero = ctk.CTkEntry(self)

        self.entry_numero.grid(
            row=6,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # BAIRRO

        ctk.CTkLabel(
            self,
            text="Bairro"
        ).grid(row=7, column=0, padx=20, sticky="w")

        self.entry_bairro = ctk.CTkEntry(self)

        self.entry_bairro.grid(
            row=8,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # CEP

        ctk.CTkLabel(
            self,
            text="CEP"
        ).grid(row=7, column=1, padx=20, sticky="w")

        self.entry_cep = ctk.CTkEntry(self)

        self.entry_cep.grid(
            row=8,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # RESTRIÇÕES

        ctk.CTkLabel(
            self,
            text="Restrições Médicas"
        ).grid(
            row=9,
            column=0,
            columnspan=2,
            padx=20,
            sticky="w"
        )

        self.entry_restricao = ctk.CTkTextbox(
            self,
            height=70
        )

        self.entry_restricao.grid(
            row=10,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

    def selecionar_foto(self):

        caminho = filedialog.askopenfilename(
            title="Selecionar Foto",
            filetypes=[
                ("Imagens", "*.png *.jpg *.jpeg *.webp")
            ]
        )

        if not caminho:
            return

        self.caminho_foto = caminho

        imagem = ctk.CTkImage(
            light_image=Image.open(caminho),
            dark_image=Image.open(caminho),
            size=(170, 170)
        )

        self.preview.configure(
            image=imagem,
            text=""
        )

        self.preview.image = imagem

    def validar(self):

        rua = self.entry_rua.get().strip()
        numero = self.entry_numero.get().strip()
        bairro = self.entry_bairro.get().strip()
        cep = self.entry_cep.get().strip()

        if rua == "":
            print("Informe a rua.")
            return False

        if numero == "":
            print("Informe o número.")
            return False

        if bairro == "":
            print("Informe o bairro.")
            return False

        if cep == "":
            print("Informe o CEP.")
            return False

        self.dados["tipo_logradouro"] = self.combo_tipo.get()
        self.dados["rua"] = rua
        self.dados["numero"] = numero
        self.dados["bairro"] = bairro
        self.dados["cep"] = cep
        self.dados["foto_path"] = self.caminho_foto
        self.dados["restricoes_medicas"] = self.entry_restricao.get(
            "1.0",
            "end"
        ).strip()

        return True