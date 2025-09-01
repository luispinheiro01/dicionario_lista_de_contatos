contatos = []

while True:
    contato = {}
    
    # Coletando informações do usuário
    contato['nome'] = input("Digite o nome do contato: ")
    contato['telefone'] = input("Digite o número de telefone: ")
    contato['email'] = input("Digite o endereço de email: ")
    
    # Adicionando o dicionário à lista de contatos
    contatos.append(contato)
    
    continuar = input("Deseja adicionar outro contato? (s/n): ")
    if continuar != 's':
        break

# Exibindo todos os contatos cadastrados
print("\nLista de contatos:")
for i, c in enumerate(contatos, start=1):
    print(f"\nContato {i}:")
    print(f"Nome: {c['nome']}")
    print(f"Telefone: {c['telefone']}")
    print(f"Email: {c['email']}")
