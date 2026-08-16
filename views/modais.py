import customtkinter as ctk
from database.crud import buscar_todos_itens, deletar_item

# =======================================================
# TELA: VER MAIS (DETALHES)
# =======================================================
def abrir_ver_mais(app, dados_sem_id, headers):
    tela_detalhes = ctk.CTkToplevel(app)
    tela_detalhes.title("Detalhes do Item")
    tela_detalhes.geometry("450x450")
    tela_detalhes.resizable(False, False)
    tela_detalhes.grab_set()

    ctk.CTkLabel(
        tela_detalhes,
        text="Ficha Completa do Item",
        font=ctk.CTkFont(size=20, weight="bold")
    ).pack(pady=(20, 10))

    frame_dados = ctk.CTkScrollableFrame(tela_detalhes, fg_color="transparent")
    frame_dados.pack(fill="both", expand=True, padx=20, pady=10)
    
    frame_dados.grid_columnconfigure(0, weight=1)
    frame_dados.grid_columnconfigure(1, weight=2)

    for i, (titulo, valor) in enumerate(zip(headers, dados_sem_id)):
        ctk.CTkLabel(
            frame_dados, text=f"{titulo}:", font=ctk.CTkFont(weight="bold"), anchor="e"
        ).grid(row=i, column=0, sticky="e", padx=(10, 5), pady=8)
        
        ctk.CTkLabel(
            frame_dados, text=str(valor), anchor="w", justify="left", wraplength=200
        ).grid(row=i, column=1, sticky="w", padx=(5, 10), pady=8)

    ctk.CTkButton(tela_detalhes, text="Fechar", command=tela_detalhes.destroy).pack(pady=20)


# =======================================================
# TELA: REMOVER ITEM
# =======================================================
def abrir_selecao_remover(app):
    tela_selec_tipo = ctk.CTkToplevel(app)
    tela_selec_tipo.title("Remover Item")
    tela_selec_tipo.geometry("500x100")
    tela_selec_tipo.resizable(False, False)
    tela_selec_tipo.grab_set()

    frame_selecao = ctk.CTkFrame(tela_selec_tipo)
    frame_selecao.pack(fill="x", padx=20, pady=10)
    
    ctk.CTkLabel(frame_selecao, text="Selecione o tipo do item:", font=ctk.CTkFont(size=14)).pack(side="left", padx=10)

    tipo_item = ctk.CTkComboBox(
        frame_selecao, values=["substratos", "tintas", "papeis", "carimbos", "chapas"]
    )
    tipo_item.set("-- selecionar --")
    tipo_item.pack(side="left", padx=10)

    label_aviso = ctk.CTkLabel(tela_selec_tipo, text="", text_color="red")
    label_aviso.pack(pady=10)

    ctk.CTkButton(
        frame_selecao, text="Selecionar", 
        command=lambda: abrir_tela_remover(app, tela_selec_tipo, tipo_item.get(), label_aviso)
    ).pack(padx=10)

def abrir_tela_remover(app, tela_anterior, tipo, label_aviso):
    if tipo == "-- selecionar --":
        label_aviso.configure(text="Por favor, selecione um tipo válido!")
        return

    tela_anterior.destroy()

    tela_remover = ctk.CTkToplevel(app)
    tela_remover.title(f"Remover {tipo.capitalize()}")
    tela_remover.geometry("600x500")
    tela_remover.resizable(False, False)
    tela_remover.grab_set()

    ctk.CTkLabel(
        tela_remover, text=f"Selecione o item de {tipo} para remover:", font=ctk.CTkFont(size=18, weight="bold")
    ).pack(pady=(20, 10))

    frame_itens = ctk.CTkScrollableFrame(tela_remover)
    frame_itens.pack(fill="both", expand=True, padx=20, pady=10)

    # Busca os itens do banco de dados SQLite
    itens_banco = buscar_todos_itens(tipo)
    
    # Criamos um dicionário para mapear o texto visual para o ID real do banco
    mapa_itens = {}
    item_selecionado = ctk.StringVar(value="")

    if not itens_banco:
        ctk.CTkLabel(frame_itens, text="Nenhum item cadastrado.").pack(pady=20)
    else:
        for item in itens_banco:
            id_item = item[0]
            # Formata os 4 primeiros campos visíveis para exibição amigável
            texto_exibicao = f"[ID: {id_item}] " + " | ".join([str(x) for x in item[1:5]])
            mapa_itens[texto_exibicao] = id_item
            
            rb = ctk.CTkRadioButton(
                frame_itens, text=texto_exibicao, variable=item_selecionado, 
                value=texto_exibicao, font=ctk.CTkFont(size=14)
            )
            rb.pack(anchor="w", padx=10, pady=8)

    rodape = ctk.CTkFrame(tela_remover, fg_color="transparent")
    rodape.pack(fill="x", padx=20, pady=15)
    
    label_erro = ctk.CTkLabel(rodape, text="", text_color="red")
    label_erro.pack()

    def verificar_e_remover():
        selecao = item_selecionado.get()
        if selecao == "":
            label_erro.configure(text="Selecione um item na lista acima antes de excluir!")
        else:
            # Pegamos o ID numérico exato que estava escondido no mapa
            id_real = mapa_itens[selecao]
            abrir_confirmacao_remocao(app, tela_remover, id_real, selecao, tipo)

    ctk.CTkButton(
        rodape, text="Excluir Selecionado", fg_color="#c93434", hover_color="#9e2a2a", 
        command=verificar_e_remover
    ).pack(pady=5)

def abrir_confirmacao_remocao(app, tela_remover, id_item, texto_item, tipo):
    tela_remover.destroy()

    tela_conf = ctk.CTkToplevel(app)
    tela_conf.title("Confirmar Exclusão")
    tela_conf.geometry("500x200")
    tela_conf.resizable(False, False)
    tela_conf.grab_set()

    ctk.CTkLabel(
        tela_conf, text="Tem certeza que deseja remover este item permanentemente?", 
        font=ctk.CTkFont(weight="bold"), text_color="red"
    ).pack(pady=(20, 5))
    
    ctk.CTkLabel(tela_conf, text=texto_item, wraplength=450).pack(pady=(0, 20))

    def executar_exclusao():
        # Executa o DELETE no banco
        deletar_item(tipo, id_item)
        # Pede para a interface principal recarregar a tabela para o item sumir
        app.carregar_abas() 
        tela_conf.destroy()

    frame_botoes = ctk.CTkFrame(tela_conf, fg_color="transparent")
    frame_botoes.pack(fill="x", padx=50)

    ctk.CTkButton(frame_botoes, text="Sim, Excluir", fg_color="#c93434", hover_color="#9e2a2a", command=executar_exclusao).pack(side="left", padx=10)
    ctk.CTkButton(frame_botoes, text="Cancelar", command=tela_conf.destroy).pack(side="right", padx=10)