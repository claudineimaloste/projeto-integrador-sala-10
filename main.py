import customtkinter as ctk

ctk.set_appearance_mode("dark")

def tela_login():
    app = ctk.CTk()
    app.title("Login")
    app.geometry("300x350")
    app.resizable(False,False)

    label_usuario = ctk.CTkLabel(app,text="Usuário",font=("Comic Sans MS",20))
    label_usuario.pack(pady=10)
    entry_usuario = ctk.CTkEntry(app,placeholder_text="Informe seu usuário")
    entry_usuario.pack(pady=5)

    label_senha = ctk.CTkLabel(app,text="Senha",font=("Comic Sans MS",20))
    label_senha.pack(pady=10)
    entry_senha = ctk.CTkEntry(app,placeholder_text="Informe sua Senha")
    entry_senha.pack(pady=5)

    botao_login = ctk.CTkButton(app,text="Login")
    botao_login.pack(pady=10)
    
    label_cadastro = ctk.CTkLabel(app, text="Não possui cadastro?",
                                  font=("Comic Sans MS",10),
                                  text_color="#00FF00")
    label_cadastro.place(relx=0.25,rely=0.64)

    botao_cadastro = ctk.CTkButton(app,text="Cadastar",font=("",10),
                                   width=25,height=10)
    botao_cadastro.place(relx=0.60,rely=0.655)





    app.mainloop()

tela_login()