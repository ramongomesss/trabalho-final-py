"""
Script de demonstração do Sistema de Gerenciamento de Biblioteca.
Este script pré-carrega dados para facilitar os testes.
"""
from interface import InterfaceBiblioteca


def carregar_dados_demo(app):
    """
    Carrega dados de demonstração no sistema.
    
    Args:
        app: Instância da InterfaceBiblioteca
    """
    print("Carregando dados de demonstração...")
    
    # Adicionar livros
    livros = [
        ("Clean Code", "Robert C. Martin", 2008),
        ("The Pragmatic Programmer", "Andrew Hunt", 1999),
        ("Design Patterns", "Gang of Four", 1994),
        ("Refactoring", "Martin Fowler", 1999),
        ("The Mythical Man-Month", "Frederick P. Brooks", 1975),
        ("Code Complete", "Steve McConnell", 2004),
    ]
    
    for titulo, autor, ano in livros:
        app.gerenciador.adicionar_livro(titulo, autor, ano)
    
    # Adicionar usuários
    usuarios = [
        ("João Silva", "MAT001"),
        ("Maria Santos", "MAT002"),
        ("Pedro Oliveira", "MAT003"),
        ("Ana Costa", "MAT004"),
        ("Carlos Ferreira", "MAT005"),
    ]
    
    for nome, matricula in usuarios:
        app.gerenciador.adicionar_usuario(nome, matricula)
    
    # Realizar alguns empréstimos
    app.gerenciador.realizar_emprestimo(1, 1)  # João pega Clean Code
    app.gerenciador.realizar_emprestimo(2, 2)  # Maria pega The Pragmatic Programmer
    app.gerenciador.realizar_emprestimo(3, 1)  # João pega Design Patterns
    
    print("✓ Dados de demonstração carregados com sucesso!")
    print("\nDados carregados:")
    print(f"  - {len(livros)} livros")
    print(f"  - {len(usuarios)} usuários")
    print(f"  - 3 empréstimos realizados")


def main():
    """Função principal."""
    app = InterfaceBiblioteca()
    
    print("\n" + "=" * 60)
    print("  SISTEMA DE GERENCIAMENTO DE BIBLIOTECA".center(60))
    print("=" * 60)
    print("\nDeseja carregar dados de demonstração? (s/n): ", end="")
    
    resposta = input().strip().lower()
    
    if resposta == 's':
        carregar_dados_demo(app)
        input("\n[Pressione ENTER para continuar...]")
    
    app.executar()


if __name__ == "__main__":
    main()
