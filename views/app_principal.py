import customtkinter as ctk
import tkinter as tk # Adicionado para ajudar com o ícone da janela
from tkinter import ttk
from PIL import Image
import os

from utils.caminhos import resource_path
from database.crud import buscar_todos_itens
from views.formularios import abrir_selecao_add, abrir_selecao_editar
from views.modais import abrir_selecao_remover, abrir_ver_mais

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.withdraw()

        # ===== SPLASH SCREEN =====
        self.splash = ctk.CTkToplevel(self)
        self.splash.title("Carregando...")
        self.splash.overrideredirect(True)
        self.splash.configure(fg_color="#e3e3e3")

        largura_splash = 450
        altura_splash = 260
        pos_x = (self.winfo_screenwidth() // 2) - (largura_splash // 2)
        pos_y = (self.winfo_screenheight() // 2) - (altura_splash // 2)
        self.splash.geometry(f"{largura_splash}x{altura_splash}+{pos_x}+{pos_y}")

        try:
            # CORREÇÃO: Agora o código procura a imagem dentro da pasta assets
            img_path = resource_path(os.path.join("assets", "logo.png"))
            img = ctk.CTkImage(light_image=Image.open(img_path), size=(120, 120))
            ctk.CTkLabel(self.splash, image=img, text="").pack(pady=(40, 10))
        except Exception as e:
            print(f"Erro ao carregar logo na splash: {e}")
            ctk.CTkLabel(self.splash, text="📦", font=ctk.CTkFont(size=80)).pack(pady=(30, 10))

        ctk.CTkLabel(
            self.splash,
            text="Sistema de Controle de Estoque\nIniciando...",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="black"
        ).pack(pady=10)

        self.splash.update()
        self.after(1500, self.mostrar_janela_principal)

    def mostrar_janela_principal(self):
        # ===== MONTAGEM DA INTERFACE PRINCIPAL =====
        self.title("Controle de Estoque")
        self.geometry("1280x720")
        self.state("zoomed")

        # ADIÇÃO: Trocar o ícone padrão da janela e da barra de tarefas do Windows
        try:
            icon_path = resource_path(os.path.join("assets", "logo.png"))
            icone_tk = tk.PhotoImage(file=icon_path)
            self.iconphoto(False, icone_tk)
        except Exception as e:
            print(f"Erro ao carregar ícone da janela: {e}")

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ===== SIDEBAR =====
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.sidebar.grid_propagate(False)

        # ADIÇÃO: Colocar a sua logo na barra lateral para aparecer em todas as abas
        try:
            logo_path = resource_path(os.path.join("assets", "logo.png"))
            logo_img = ctk.CTkImage(light_image=Image.open(logo_path), size=(100, 100))
            ctk.CTkLabel(self.sidebar, image=logo_img, text="").pack(pady=(20, 10))
        except Exception:
            pass # Se falhar, segue o baile sem quebrar o app

        ctk.CTkLabel(
            self.sidebar,
            text="Controle de Estoque",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=(0, 30), padx=20)

        ctk.CTkButton(self.sidebar, text="Adicionar Item", command=self.mostrar_selecionar_tipo_add).pack(fill="x", padx=20, pady=5)
        ctk.CTkButton(self.sidebar, text="Remover Item", command=self.mostrar_selecionar_tipo_remover).pack(fill="x", padx=20, pady=5)
        ctk.CTkButton(self.sidebar, text="Editar Item", command=self.mostrar_selecionar_tipo_editar).pack(fill="x", padx=20, pady=5)

        # ===== ABAS =====
        self.tabs = ctk.CTkTabview(self)
        self.tabs.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        self.tab_substratos = self.tabs.add("Substratos")
        self.tab_tintas = self.tabs.add("Tintas")
        self.tab_papel = self.tabs.add("Papéis")
        self.tab_carimbos = self.tabs.add("Carimbos")
        self.tab_chapas = self.tabs.add("Chapas")

        self.carregar_abas()

        self.splash.destroy()
        self.deiconify()

    def carregar_abas(self):
        # Substituímos as leituras de CSV por buscas direto no Banco de Dados SQLite
        
        substratos = buscar_todos_itens("substratos")
        self.criar_tabela(
            parent=self.tab_substratos,
            titulo="Substratos",
            headers=["Material", "Modelo", "Largura(m)", "Comprimento(m)", "Preço(R$)", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"],
            dados=substratos
        )

        tintas = buscar_todos_itens("tintas")
        self.criar_tabela(
            parent=self.tab_tintas,
            titulo="Tintas",
            headers=["Marca", "Cor", "Tipo", "Quantidade", "Preço(R$)", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"],
            dados=tintas
        )

        papeis = buscar_todos_itens("papeis")
        self.criar_tabela(
            parent=self.tab_papel,
            titulo="Papéis",
            headers=["Tipo", "Gramatura", "Largura(m)", "Comprimento(m)", "Preço(R$)", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"],
            dados=papeis
        )

        carimbos = buscar_todos_itens("carimbos")
        self.criar_tabela(
            parent=self.tab_carimbos,
            titulo="Carimbos",
            headers=["Modelo", "Tamanho", "Preço(R$)", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"],
            dados=carimbos
        )

        chapas = buscar_todos_itens("chapas")
        self.criar_tabela(
            parent=self.tab_chapas,
            titulo="Chapas",
            headers=["Material", "Espessura(mm)", "Largura(m)", "Comprimento(m)", "Preço(R$)", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"],
            dados=chapas
        )

    def criar_tabela(self, parent, titulo, headers, dados):
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_rowconfigure(3, weight=1)

        ctk.CTkLabel(parent, text=titulo, font=ctk.CTkFont(size=22, weight="bold")).grid(row=0, column=0, sticky="w", pady=(0, 20))

        topbar = ctk.CTkFrame(parent)
        topbar.grid(row=1, column=0, sticky="ew", pady=5)
        topbar.grid_columnconfigure(0, weight=1)

        entry_busca = ctk.CTkEntry(topbar, placeholder_text="Buscar itens...")
        entry_busca.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        btn_filtrar = ctk.CTkButton(topbar, text="Filtrar", width=100)
        btn_filtrar.grid(row=0, column=1)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#e3e3e3", foreground="black", rowheight=40, fieldbackground="#e3e3e3", borderwidth=0, font=('Arial', 13))
        style.map('Treeview', background=[('selected', '#1f6aa5')], foreground=[('selected', 'white')])
        style.configure("Treeview.Heading", background="#1D80B9", foreground="white", relief="flat", borderwidth=0, font=('Arial', 14, 'bold'))
        style.map("Treeview.Heading", background=[('active', '#3d516e')])

        moldura = ctk.CTkFrame(parent, corner_radius=7, fg_color="#e3e3e3", border_color="#2b3950", border_width=2)
        moldura.grid(row=3, column=0, sticky="nsew", pady=(0, 10), padx=5)
        moldura.grid_columnconfigure(0, weight=1)
        moldura.grid_rowconfigure(0, weight=1)

        colunas_visiveis = headers[:4]
        tree = ttk.Treeview(moldura, columns=colunas_visiveis, show="headings", style="Treeview")
        tree.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)

        scrollbar = ctk.CTkScrollbar(moldura, orientation="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns", pady=3, padx=(0, 3))

        larguras = [150, 150, 150, 300]
        for i, col in enumerate(colunas_visiveis):
            tree.heading(col, text=col, anchor="w")
            tree.column(col, width=larguras[i], anchor="w")

        tree.tag_configure("par", background="#e3e3e3")
        tree.tag_configure("impar", background="#f2f2f2")

        def atualizar_linhas(termo=""):
            for item in tree.get_children():
                tree.delete(item)

            termo = termo.strip().lower()
            linha_visual = 0
            
            # O banco de dados NÃO traz cabeçalho, então iteramos a lista inteira
            for linha in dados:
                linha_str = " ".join([str(item) for item in linha]).lower()
                
                if termo == "" or termo in linha_str:
                    tag_cor = "par" if linha_visual % 2 == 0 else "impar"
                    
                    # linha[0] é o ID do banco. Exibimos da posição 1 até a 4 (linha[1:5])
                    id_banco = str(linha[0]) 
                    tree.insert("", "end", values=linha[1:5], tags=(id_banco, tag_cor))
                    linha_visual += 1

        btn_filtrar.configure(command=lambda: atualizar_linhas(entry_busca.get()))
        entry_busca.bind("<Return>", lambda event: atualizar_linhas(entry_busca.get()))

        def ao_duplo_clique(event):
            item_selecionado = tree.selection()
            if not item_selecionado:
                return 
            
            # Pega o ID gravado na tag da linha selecionada
            id_banco = tree.item(item_selecionado[0], "tags")[0]
            
            # Busca na lista "dados" a linha inteira que possui esse ID
            linha_completa = next(l for l in dados if str(l[0]) == id_banco)
            
            # Passamos os dados sem o ID (posição 1 em diante) para a janela "Ver Mais"
            self.ver_mais(linha_completa[1:], headers)

        tree.bind("<Double-1>", ao_duplo_clique)
        atualizar_linhas()

    # =========================================================
    # ESQUELETOS (STUBS) PARA AS PRÓXIMAS TELAS
    # =========================================================
    def mostrar_selecionar_tipo_add(self):
        # Chama a função que importamos e passa a classe App inteira (self) para ela
        abrir_selecao_add(self)

    def mostrar_selecionar_tipo_remover(self):
        abrir_selecao_remover(self)

    def mostrar_selecionar_tipo_editar(self):
        abrir_selecao_editar(self)

    def ver_mais(self, dados_sem_id, headers):
        abrir_ver_mais(self, dados_sem_id, headers)