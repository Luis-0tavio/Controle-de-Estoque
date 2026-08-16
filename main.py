import customtkinter as ctk
from database.conexao import inicializar_banco
from views.app_principal import App

if __name__ == "__main__":
    # 1. Garante que o banco e as tabelas existam antes de ligar a interface
    inicializar_banco()
    
    # 2. Configurações globais do tema
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    
    # 3. Dá o start na aplicação
    app = App()
    app.mainloop()