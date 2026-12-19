usuario = input("Usuário: ")
senha = input("Senha: ")

consulta = (
    "SELECT * FROM usuarios WHERE nome = '"
    + usuario
    + "' AND senha = '"
    + senha
    + "'"
)

print(consulta)