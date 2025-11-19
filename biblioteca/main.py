"""
Arquivo principal do Sistema de Gerenciamento de Biblioteca.
Execute este arquivo para iniciar o sistema.
"""
from interface import InterfaceBiblioteca


def main():
    """Função principal."""
    app = InterfaceBiblioteca()
    app.executar()


if __name__ == "__main__":
    main()
