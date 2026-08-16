import customtkinter as ctk
from database.crud import inserir_item
from database.crud import inserir_item, buscar_todos_itens, atualizar_item

def abrir_selecao_add(app):
    """Abre a janelinha para escolher qual categoria de item adicionar."""
    tela_selec_tipo = ctk.CTkToplevel(app)
    tela_selec_tipo.title("Adicionar Item")
    tela_selec_tipo.geometry("500x100")
    tela_selec_tipo.resizable(False, False)
    tela_selec_tipo.grab_set()

    frame_selecao = ctk.CTkFrame(tela_selec_tipo)
    frame_selecao.pack(fill="x", padx=20, pady=10)
    
    ctk.CTkLabel(
        frame_selecao, text="Selecione o tipo do item:", font=ctk.CTkFont(size=14)
    ).pack(side="left", padx=10)

    tipo_item = ctk.CTkComboBox(
        frame_selecao,
        values=["substratos", "tintas", "papeis", "carimbos", "chapas"]
    )
    tipo_item.set("-- selecionar --")
    tipo_item.pack(side="left", padx=10)

    # Label para mensagens de erro
    label_aviso = ctk.CTkLabel(tela_selec_tipo, text="", text_color="red")
    label_aviso.pack(pady=10)

    ctk.CTkButton(
        frame_selecao, 
        text="Selecionar", 
        command=lambda: abrir_formulario_add(app, tela_selec_tipo, tipo_item.get(), label_aviso)
    ).pack(padx=10)

def abrir_formulario_add(app, tela_anterior, tipo, label_aviso):
    """Abre o formulário completo baseado na categoria escolhida."""
    if tipo == "-- selecionar --":
        label_aviso.configure(text="Por favor, selecione um tipo válido!")
        return

    # Fecha a janelinha de seleção
    tela_anterior.destroy()

    tela_form = ctk.CTkToplevel(app)
    tela_form.title(f"Adicionar {tipo.capitalize()}")
    tela_form.geometry("500x550")
    tela_form.resizable(False, False)
    tela_form.grab_set()

    ctk.CTkLabel(
        tela_form, 
        text=f"Novo Cadastro: {tipo.capitalize()}", 
        font=ctk.CTkFont(size=20, weight="bold")
    ).pack(pady=(20, 10))

    form = ctk.CTkScrollableFrame(tela_form, fg_color="transparent")
    form.pack(fill="both", expand=True, padx=20, pady=10)

    # Define os campos dinamicamente.
    if tipo == "substratos":
        labels = ["Material", "Modelo", "Largura", "Comprimento", "Preço", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]
    elif tipo == "tintas":
        labels = ["Marca", "Cor", "Tipo", "Quantidade", "Preço", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]
    elif tipo == "papeis":
        labels = ["Tipo", "Gramatura", "Largura", "Comprimento", "Preço", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]
    elif tipo == "carimbos":
        labels = ["Modelo", "Tamanho", "Preço", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]
    elif tipo == "chapas":
        labels = ["Material", "Espessura", "Largura", "Comprimento", "Preço", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]

    entries = {}
    for i, texto in enumerate(labels):
        ctk.CTkLabel(form, text=f"{texto}:", font=ctk.CTkFont(weight="bold")).grid(row=i, column=0, sticky="e", padx=10, pady=12)
        entry = ctk.CTkEntry(form, width=280) 
        entry.grid(row=i, column=1, sticky="w", pady=12)
        entries[texto] = entry

    feedback_label = ctk.CTkLabel(form, text="", text_color="green")
    feedback_label.grid(row=len(labels)+1, column=0, columnspan=2, pady=10)

    ctk.CTkButton(
        form, text="Adicionar ao Banco", 
        command=lambda: salvar_novo_item(app, tela_form, feedback_label, entries, tipo)
    ).grid(row=len(labels), column=0, columnspan=2, pady=20)

def salvar_novo_item(app, tela_form, feedback_label, entries, tabela):

    """Coleta os dados, injeta no SQLite e atualiza a interface."""
    # Extrai o texto de todos os campos
    valores = [entry.get().strip() for entry in entries.values()]
    
    # Validação simples
    if "" in valores:
        feedback_label.configure(text="Por favor, preencha todos os campos!", text_color="red")
        return

    try:
        # Envia os dados para a função do banco de dados (crud.py)
        inserir_item(tabela, valores)
        
        feedback_label.configure(text=f"Item gravado em '{tabela}' com sucesso!", text_color="green")
        
        # Faz a janela principal (App) recarregar a tabela para o item novo aparecer imediatamente
        app.carregar_abas()
        
        # Fecha a janela de formulário após 1.5 segundos
        tela_form.after(1500, tela_form.destroy)
        
    except Exception as e:
        feedback_label.configure(text=f"Erro de Banco de Dados: {e}", text_color="red")

# =======================================================
# TELA: EDITAR ITEM
# =======================================================
def abrir_selecao_editar(app):
    tela_selec = ctk.CTkToplevel(app)
    tela_selec.title("Editar Item")
    tela_selec.geometry("500x100")
    tela_selec.resizable(False, False)
    tela_selec.grab_set()

    frame_selecao = ctk.CTkFrame(tela_selec)
    frame_selecao.pack(fill="x", padx=20, pady=10)

    ctk.CTkLabel(frame_selecao, text="Selecione o tipo do item:", font=ctk.CTkFont(size=14)).pack(side="left", padx=10)

    tipo_item = ctk.CTkComboBox(frame_selecao, values=["substratos", "tintas", "papeis", "carimbos", "chapas"])
    tipo_item.set("-- selecionar --")
    tipo_item.pack(side="left", padx=10)

    label_aviso = ctk.CTkLabel(tela_selec, text="", text_color="red")
    label_aviso.pack(pady=10)

    ctk.CTkButton(
        frame_selecao, text="Selecionar",
        command=lambda: abrir_lista_editar(app, tela_selec, tipo_item.get(), label_aviso)
    ).pack(padx=10)

def abrir_lista_editar(app, tela_anterior, tipo, label_aviso):
    if tipo == "-- selecionar --":
        label_aviso.configure(text="Por favor, selecione um tipo válido!")
        return

    tela_anterior.destroy()

    tela_lista = ctk.CTkToplevel(app)
    tela_lista.title(f"Editar {tipo.capitalize()}")
    tela_lista.geometry("600x500")
    tela_lista.resizable(False, False)
    tela_lista.grab_set()

    ctk.CTkLabel(
        tela_lista, text=f"Selecione o item de {tipo} para editar:", font=ctk.CTkFont(size=18, weight="bold")
    ).pack(pady=(20, 10))

    frame_itens = ctk.CTkScrollableFrame(tela_lista)
    frame_itens.pack(fill="both", expand=True, padx=20, pady=10)

    itens_banco = buscar_todos_itens(tipo)
    
    # Este mapa guarda a linha inteira do banco para preenchermos o formulário depois!
    mapa_itens = {}
    item_selecionado = ctk.StringVar(value="")

    if not itens_banco:
        ctk.CTkLabel(frame_itens, text="Nenhum item cadastrado.").pack(pady=20)
    else:
        for item in itens_banco:
            id_item = item[0]
            texto_exibicao = f"[ID: {id_item}] " + " | ".join([str(x) for x in item[1:5]])
            mapa_itens[texto_exibicao] = item 
            
            rb = ctk.CTkRadioButton(
                frame_itens, text=texto_exibicao, variable=item_selecionado, 
                value=texto_exibicao, font=ctk.CTkFont(size=14)
            )
            rb.pack(anchor="w", padx=10, pady=8)

    rodape = ctk.CTkFrame(tela_lista, fg_color="transparent")
    rodape.pack(fill="x", padx=20, pady=15)
    
    label_erro = ctk.CTkLabel(rodape, text="", text_color="red")
    label_erro.pack()

    def avancar_para_form():
        selecao = item_selecionado.get()
        if selecao == "":
            label_erro.configure(text="Selecione um item na lista acima para avançar!")
        else:
            dados_completos_item = mapa_itens[selecao]
            abrir_formulario_editar(app, tela_lista, tipo, dados_completos_item)

    ctk.CTkButton(rodape, text="Avançar para Edição", command=avancar_para_form).pack(pady=5)

def abrir_formulario_editar(app, tela_anterior, tipo, dados_completos_item):
    tela_anterior.destroy()

    id_item = dados_completos_item[0]
    # Ignora o ID para criar as caixas de texto apenas para os dados
    dados_sem_id = dados_completos_item[1:]

    tela_form = ctk.CTkToplevel(app)
    tela_form.title(f"Editando {tipo.capitalize()}")
    tela_form.geometry("500x550")
    tela_form.resizable(False, False)
    tela_form.grab_set()

    ctk.CTkLabel(tela_form, text=f"Editando Registro ID: {id_item}", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=(20, 10))

    form = ctk.CTkScrollableFrame(tela_form, fg_color="transparent")
    form.pack(fill="both", expand=True, padx=20, pady=10)

    if tipo == "substratos":
        labels = ["Material", "Modelo", "Largura", "Comprimento", "Preço", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]
    elif tipo == "tintas":
        labels = ["Marca", "Cor", "Tipo", "Quantidade", "Preço", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]
    elif tipo == "papeis":
        labels = ["Tipo", "Gramatura", "Largura", "Comprimento", "Preço", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]
    elif tipo == "carimbos":
        labels = ["Modelo", "Tamanho", "Preço", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]
    elif tipo == "chapas":
        labels = ["Material", "Espessura", "Largura", "Comprimento", "Preço", "Marca", "Data de Compra", "Data de Validade", "Data de Início de Uso", "Fornecedor"]

    entries = {}
    for i, texto in enumerate(labels):
        ctk.CTkLabel(form, text=f"{texto}:", font=ctk.CTkFont(weight="bold")).grid(row=i, column=0, sticky="e", padx=10, pady=12)
        entry = ctk.CTkEntry(form, width=280)
        entry.grid(row=i, column=1, sticky="w", pady=12)
        
        # Injeta o valor que veio do banco de dados direto na caixa de texto
        if i < len(dados_sem_id):
            entry.insert(0, str(dados_sem_id[i]))
            
        entries[texto] = entry

    feedback_label = ctk.CTkLabel(form, text="", text_color="green")
    feedback_label.grid(row=len(labels)+1, column=0, columnspan=2, pady=10)

    ctk.CTkButton(
        form, text="Salvar Alterações", 
        command=lambda: salvar_edicao_item(app, tela_form, feedback_label, entries, tipo, id_item)
    ).grid(row=len(labels), column=0, columnspan=2, pady=20)

def salvar_edicao_item(app, tela_form, feedback_label, entries, tabela, id_item):
    valores = [entry.get().strip() for entry in entries.values()]
    
    if "" in valores:
        feedback_label.configure(text="Por favor, preencha todos os campos!", text_color="red")
        return

    try:
        # Envia a ordem de UPDATE para o SQLite
        atualizar_item(tabela, id_item, valores)
        
        feedback_label.configure(text="Item atualizado com sucesso!", text_color="green")
        app.carregar_abas()
        tela_form.after(1500, tela_form.destroy)
        
    except Exception as e:
        feedback_label.configure(text=f"Erro de Banco de Dados: {e}", text_color="red")