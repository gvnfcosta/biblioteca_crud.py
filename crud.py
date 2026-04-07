from livro import Livro
import storage

def cadastrar():
    livros = storage.carregar()

    titulo = input("Título: ")
    autor = input("Autor: ")
    ano = input("Ano: ")

    novo_id = 1 if not livros else livros[-1].id + 1

    livro = Livro(novo_id, titulo, autor, ano)
    livros.append(livro)

    storage.salvar(livros)
    print("✅ Livro cadastrado!\n")


def consultar():
    livros = storage.carregar()

    if not livros:
        print("Nenhum livro cadastrado.\n")
        return

    print("\nLista de livros:\n")
    print(f"{'ID':<3} | {'Título':<20} | {'Autor':<15} | {'Ano':<3}")
    print("-" * 60)

    for l in livros:
        print(f"{l.id:<3} | {l.titulo:<20} | {l.autor:<15} | {l.ano:<3}")
        print("-" * 60)
    print()


def excluir():
    livros = storage.carregar()

    if not livros:
        print("📭 Nenhum livro para excluir.\n")
        return

    consultar()
    try:
        id_excluir = int(input("Digite o ID: "))
    except ValueError:
        print("❌ ID inválido.\n")
        return

    novos = [l for l in livros if l.id != id_excluir]

    if len(novos) == len(livros):
        print("❌ Livro não encontrado.\n")
    else:
        storage.salvar(novos)
        print("🗑️ Excluído com sucesso!\n")