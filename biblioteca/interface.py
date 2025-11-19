"""
Módulo com a interface do usuário e menu principal da biblioteca.
"""
from gerenciador import GerenciadorBiblioteca
from models import Usuario, Livro
import os


class InterfaceBiblioteca:
    """
    Gerencia a interface de interação com o usuário.
    """
    
    def __init__(self):
        """Inicializa a interface com um gerenciador."""
        self.gerenciador = GerenciadorBiblioteca()
    
    def limpar_tela(self):
        """Limpa a tela do console."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pausar(self):
        """Pausa a execução aguardando entrada do usuário."""
        input("\n[Pressione ENTER para continuar...]")
    
    def exibir_titulo(self, titulo):
        """
        Exibe um título formatado.
        
        Args:
            titulo: Texto do título
        """
        print("\n" + "=" * 60)
        print(f"  {titulo.center(56)}")
        print("=" * 60 + "\n")
    
    def exibir_menu_principal(self):
        """Exibe o menu principal e retorna a opção escolhida."""
        self.limpar_tela()
        self.exibir_titulo("SISTEMA DE GERENCIAMENTO DE BIBLIOTECA")
        
        print("1. Gerenciar Livros")
        print("2. Gerenciar Usuários")
        print("3. Gerenciar Empréstimos")
        print("4. Relatórios")
        print("0. Sair")
        
        return input("\nEscolha uma opção: ").strip()
    
    # =============== MENU LIVROS ===============
    
    def menu_livros(self):
        """Menu para gerenciar livros."""
        while True:
            self.limpar_tela()
            self.exibir_titulo("GERENCIAR LIVROS")
            
            print("1. Listar todos os livros")
            print("2. Listar livros disponíveis")
            print("3. Cadastrar novo livro")
            print("4. Editar livro")
            print("5. Remover livro")
            print("0. Voltar")
            
            opcao = input("\nEscolha uma opção: ").strip()
            
            if opcao == "1":
                self.listar_livros()
            elif opcao == "2":
                self.listar_livros_disponiveis()
            elif opcao == "3":
                self.cadastrar_livro()
            elif opcao == "4":
                self.editar_livro()
            elif opcao == "5":
                self.remover_livro()
            elif opcao == "0":
                break
            else:
                print("Opção inválida!")
                self.pausar()
    
    def listar_livros(self):
        """Lista todos os livros cadastrados."""
        self.limpar_tela()
        self.exibir_titulo("LISTAR TODOS OS LIVROS")
        
        livros = self.gerenciador.listar_livros()
        
        if not livros:
            print("Nenhum livro cadastrado.")
        else:
            for livro in livros:
                print(livro)
        
        self.pausar()
    
    def listar_livros_disponiveis(self):
        """Lista todos os livros disponíveis."""
        self.limpar_tela()
        self.exibir_titulo("LISTAR LIVROS DISPONÍVEIS")
        
        livros = self.gerenciador.listar_livros_disponiveis()
        
        if not livros:
            print("Nenhum livro disponível no momento.")
        else:
            for livro in livros:
                print(livro)
        
        self.pausar()
    
    def cadastrar_livro(self):
        """Cadastra um novo livro."""
        self.limpar_tela()
        self.exibir_titulo("CADASTRAR NOVO LIVRO")
        
        try:
            titulo = input("Digite o título do livro: ").strip()
            if not titulo:
                print("Erro: O título não pode estar vazio!")
                self.pausar()
                return
            
            autor = input("Digite o autor do livro: ").strip()
            if not autor:
                print("Erro: O autor não pode estar vazio!")
                self.pausar()
                return
            
            try:
                ano = int(input("Digite o ano de publicação: ").strip())
                if ano < 0 or ano > 2025:
                    print("Erro: Ano inválido!")
                    self.pausar()
                    return
            except ValueError:
                print("Erro: O ano deve ser um número inteiro!")
                self.pausar()
                return
            
            livro = self.gerenciador.adicionar_livro(titulo, autor, ano)
            print(f"\n✓ Livro cadastrado com sucesso!")
            print(f"ID do livro: {livro.id}")
            
        except Exception as e:
            print(f"Erro ao cadastrar livro: {e}")
        
        self.pausar()
    
    def editar_livro(self):
        """Edita informações de um livro."""
        self.limpar_tela()
        self.exibir_titulo("EDITAR LIVRO")
        
        try:
            livro_id = int(input("Digite o ID do livro a editar: ").strip())
            
            livro = self.gerenciador.buscar_livro_por_id(livro_id)
            if not livro:
                print("Erro: Livro não encontrado!")
                self.pausar()
                return
            
            print(f"\nLivro atual: {livro}")
            
            print("\nDigite os novos valores (deixe em branco para não alterar):")
            
            novo_titulo = input("Novo título: ").strip()
            novo_autor = input("Novo autor: ").strip()
            
            novo_ano = None
            try:
                ano_input = input("Novo ano: ").strip()
                if ano_input:
                    novo_ano = int(ano_input)
                    if novo_ano < 0 or novo_ano > 2025:
                        print("Erro: Ano inválido!")
                        self.pausar()
                        return
            except ValueError:
                print("Erro: O ano deve ser um número inteiro!")
                self.pausar()
                return
            
            sucesso = self.gerenciador.editar_livro(
                livro_id,
                novo_titulo if novo_titulo else None,
                novo_autor if novo_autor else None,
                novo_ano
            )
            
            if sucesso:
                print("\n✓ Livro editado com sucesso!")
                print(f"Livro atualizado: {self.gerenciador.buscar_livro_por_id(livro_id)}")
            else:
                print("Erro ao editar livro!")
        
        except ValueError:
            print("Erro: ID deve ser um número inteiro!")
        except Exception as e:
            print(f"Erro ao editar livro: {e}")
        
        self.pausar()
    
    def remover_livro(self):
        """Remove um livro."""
        self.limpar_tela()
        self.exibir_titulo("REMOVER LIVRO")
        
        try:
            livro_id = int(input("Digite o ID do livro a remover: ").strip())
            
            livro = self.gerenciador.buscar_livro_por_id(livro_id)
            if not livro:
                print("Erro: Livro não encontrado!")
                self.pausar()
                return
            
            print(f"\nLivro a remover: {livro}")
            confirmar = input("\nTem certeza que deseja remover? (s/n): ").strip().lower()
            
            if confirmar == 's':
                sucesso = self.gerenciador.remover_livro(livro_id)
                if sucesso:
                    print("\n✓ Livro removido com sucesso!")
                else:
                    print("Erro: Não é possível remover livro com empréstimo ativo!")
            else:
                print("Operação cancelada.")
        
        except ValueError:
            print("Erro: ID deve ser um número inteiro!")
        except Exception as e:
            print(f"Erro ao remover livro: {e}")
        
        self.pausar()
    
    # =============== MENU USUÁRIOS ===============
    
    def menu_usuarios(self):
        """Menu para gerenciar usuários."""
        while True:
            self.limpar_tela()
            self.exibir_titulo("GERENCIAR USUÁRIOS")
            
            print("1. Listar todos os usuários")
            print("2. Cadastrar novo usuário")
            print("3. Listar empréstimos de um usuário")
            print("0. Voltar")
            
            opcao = input("\nEscolha uma opção: ").strip()
            
            if opcao == "1":
                self.listar_usuarios()
            elif opcao == "2":
                self.cadastrar_usuario()
            elif opcao == "3":
                self.listar_emprestimos_usuario()
            elif opcao == "0":
                break
            else:
                print("Opção inválida!")
                self.pausar()
    
    def listar_usuarios(self):
        """Lista todos os usuários."""
        self.limpar_tela()
        self.exibir_titulo("LISTAR USUÁRIOS")
        
        usuarios = self.gerenciador.listar_usuarios()
        
        if not usuarios:
            print("Nenhum usuário cadastrado.")
        else:
            for usuario in usuarios:
                print(usuario)
        
        self.pausar()
    
    def cadastrar_usuario(self):
        """Cadastra um novo usuário."""
        self.limpar_tela()
        self.exibir_titulo("CADASTRAR NOVO USUÁRIO")
        
        try:
            nome = input("Digite o nome do usuário: ").strip()
            if not nome:
                print("Erro: O nome não pode estar vazio!")
                self.pausar()
                return
            
            matricula = input("Digite a matrícula do usuário: ").strip()
            if not matricula:
                print("Erro: A matrícula não pode estar vazia!")
                self.pausar()
                return
            
            usuario = self.gerenciador.adicionar_usuario(nome, matricula)
            
            if usuario:
                print(f"\n✓ Usuário cadastrado com sucesso!")
                print(f"ID do usuário: {usuario.id}")
            else:
                print("Erro: Matrícula já cadastrada!")
        
        except Exception as e:
            print(f"Erro ao cadastrar usuário: {e}")
        
        self.pausar()
    
    def listar_emprestimos_usuario(self):
        """Lista empréstimos de um usuário."""
        self.limpar_tela()
        self.exibir_titulo("LISTAR EMPRÉSTIMOS DE UM USUÁRIO")
        
        try:
            usuario_id = int(input("Digite o ID do usuário: ").strip())
            
            usuario = self.gerenciador.buscar_usuario_por_id(usuario_id)
            if not usuario:
                print("Erro: Usuário não encontrado!")
                self.pausar()
                return
            
            print(f"\nHistórico de empréstimos de: {usuario.nome}")
            print("-" * 60)
            
            emprestimos = self.gerenciador.listar_emprestimos_usuario(usuario_id)
            
            if not emprestimos:
                print("Este usuário não tem empréstimos registrados.")
            else:
                for i, emprestimo in enumerate(emprestimos, 1):
                    print(f"\n{i}. {emprestimo}")
        
        except ValueError:
            print("Erro: ID deve ser um número inteiro!")
        except Exception as e:
            print(f"Erro: {e}")
        
        self.pausar()
    
    # =============== MENU EMPRÉSTIMOS ===============
    
    def menu_emprestimos(self):
        """Menu para gerenciar empréstimos."""
        while True:
            self.limpar_tela()
            self.exibir_titulo("GERENCIAR EMPRÉSTIMOS")
            
            print("1. Listar empréstimos ativos")
            print("2. Realizar empréstimo")
            print("3. Devolver livro")
            print("4. Listar empréstimos atrasados")
            print("0. Voltar")
            
            opcao = input("\nEscolha uma opção: ").strip()
            
            if opcao == "1":
                self.listar_emprestimos_ativos()
            elif opcao == "2":
                self.realizar_emprestimo()
            elif opcao == "3":
                self.devolver_livro()
            elif opcao == "4":
                self.listar_atrasados()
            elif opcao == "0":
                break
            else:
                print("Opção inválida!")
                self.pausar()
    
    def listar_emprestimos_ativos(self):
        """Lista empréstimos ativos."""
        self.limpar_tela()
        self.exibir_titulo("EMPRÉSTIMOS ATIVOS")
        
        emprestimos = self.gerenciador.listar_emprestimos_ativo()
        
        if not emprestimos:
            print("Nenhum empréstimo ativo no momento.")
        else:
            for emprestimo in emprestimos:
                print(emprestimo)
        
        self.pausar()
    
    def realizar_emprestimo(self):
        """Realiza um empréstimo de livro."""
        self.limpar_tela()
        self.exibir_titulo("REALIZAR EMPRÉSTIMO")
        
        try:
            # Listar livros disponíveis
            livros_disponiveis = self.gerenciador.listar_livros_disponiveis()
            if not livros_disponiveis:
                print("Nenhum livro disponível no momento.")
                self.pausar()
                return
            
            print("\nLivros Disponíveis:")
            for livro in livros_disponiveis:
                print(livro)
            
            livro_id = int(input("\nDigite o ID do livro a emprestar: ").strip())
            livro = self.gerenciador.buscar_livro_por_id(livro_id)
            
            if not livro:
                print("Erro: Livro não encontrado!")
                self.pausar()
                return
            
            if not livro.disponivel:
                print("Erro: Este livro não está disponível!")
                self.pausar()
                return
            
            # Listar usuários
            usuarios = self.gerenciador.listar_usuarios()
            if not usuarios:
                print("\nNenhum usuário cadastrado. Cadastre um usuário primeiro.")
                self.pausar()
                return
            
            print("\nUsuários Cadastrados:")
            for usuario in usuarios:
                print(usuario)
            
            usuario_id = int(input("\nDigite o ID do usuário: ").strip())
            usuario = self.gerenciador.buscar_usuario_por_id(usuario_id)
            
            if not usuario:
                print("Erro: Usuário não encontrado!")
                self.pausar()
                return
            
            emprestimo = self.gerenciador.realizar_emprestimo(livro_id, usuario_id)
            
            if emprestimo:
                print(f"\n✓ Empréstimo realizado com sucesso!")
                print(f"ID do empréstimo: {emprestimo.id}")
                print(f"\nDetalhes do empréstimo:")
                print(emprestimo)
            else:
                print("Erro ao realizar empréstimo!")
        
        except ValueError:
            print("Erro: IDs devem ser números inteiros!")
        except Exception as e:
            print(f"Erro ao realizar empréstimo: {e}")
        
        self.pausar()
    
    def devolver_livro(self):
        """Realiza a devolução de um livro."""
        self.limpar_tela()
        self.exibir_titulo("DEVOLVER LIVRO")
        
        try:
            emprestimos_ativos = self.gerenciador.listar_emprestimos_ativo()
            
            if not emprestimos_ativos:
                print("Nenhum empréstimo ativo para devolver.")
                self.pausar()
                return
            
            print("Empréstimos Ativos:")
            for emprestimo in emprestimos_ativos:
                print(emprestimo)
            
            emprestimo_id = int(input("\nDigite o ID do empréstimo a devolver: ").strip())
            emprestimo = self.gerenciador.buscar_emprestimo_por_id(emprestimo_id)
            
            if not emprestimo:
                print("Erro: Empréstimo não encontrado!")
                self.pausar()
                return
            
            if emprestimo.data_devolucao_real is not None:
                print("Erro: Este empréstimo já foi devolvido!")
                self.pausar()
                return
            
            sucesso = self.gerenciador.devolver_emprestimo(emprestimo_id)
            
            if sucesso:
                print(f"\n✓ Livro devolvido com sucesso!")
                emprestimo = self.gerenciador.buscar_emprestimo_por_id(emprestimo_id)
                print(f"Detalhes da devolução:")
                print(emprestimo)
            else:
                print("Erro ao devolver livro!")
        
        except ValueError:
            print("Erro: ID deve ser um número inteiro!")
        except Exception as e:
            print(f"Erro ao devolver livro: {e}")
        
        self.pausar()
    
    def listar_atrasados(self):
        """Lista empréstimos atrasados."""
        self.limpar_tela()
        self.exibir_titulo("EMPRÉSTIMOS ATRASADOS")
        
        atrasados = self.gerenciador.listar_emprestimos_atrasados()
        
        if not atrasados:
            print("Nenhum empréstimo atrasado no momento.")
        else:
            print(f"Total de empréstimos atrasados: {len(atrasados)}\n")
            for emprestimo in atrasados:
                print(emprestimo)
        
        self.pausar()
    
    # =============== RELATÓRIOS ===============
    
    def menu_relatorios(self):
        """Menu de relatórios."""
        while True:
            self.limpar_tela()
            self.exibir_titulo("RELATÓRIOS")
            
            print("1. Resumo geral da biblioteca")
            print("2. Livros mais emprestados")
            print("3. Usuários com mais empréstimos")
            print("0. Voltar")
            
            opcao = input("\nEscolha uma opção: ").strip()
            
            if opcao == "1":
                self.resumo_geral()
            elif opcao == "2":
                self.livros_mais_emprestados()
            elif opcao == "3":
                self.usuarios_mais_emprestimos()
            elif opcao == "0":
                break
            else:
                print("Opção inválida!")
                self.pausar()
    
    def resumo_geral(self):
        """Exibe um resumo geral da biblioteca."""
        self.limpar_tela()
        self.exibir_titulo("RESUMO GERAL DA BIBLIOTECA")
        
        total_livros = len(self.gerenciador.listar_livros())
        livros_disponiveis = len(self.gerenciador.listar_livros_disponiveis())
        livros_emprestados = total_livros - livros_disponiveis
        
        total_usuarios = len(self.gerenciador.listar_usuarios())
        
        emprestimos_ativos = len(self.gerenciador.listar_emprestimos_ativo())
        emprestimos_totais = len(self.gerenciador.emprestimos)
        
        atrasados = len(self.gerenciador.listar_emprestimos_atrasados())
        
        print(f"Total de Livros: {total_livros}")
        print(f"Livros Disponíveis: {livros_disponiveis}")
        print(f"Livros Emprestados: {livros_emprestados}")
        print(f"\nTotal de Usuários: {total_usuarios}")
        print(f"\nEmpréstimos Ativos: {emprestimos_ativos}")
        print(f"Total de Empréstimos (histórico): {emprestimos_totais}")
        print(f"Empréstimos Atrasados: {atrasados}")
        
        self.pausar()
    
    def livros_mais_emprestados(self):
        """Exibe os livros mais emprestados."""
        self.limpar_tela()
        self.exibir_titulo("LIVROS MAIS EMPRESTADOS")
        
        # Contar empréstimos por livro
        contagem_livros = {}
        for emprestimo in self.gerenciador.emprestimos:
            livro_id = emprestimo.livro.id
            if livro_id not in contagem_livros:
                contagem_livros[livro_id] = {"livro": emprestimo.livro, "vezes": 0}
            contagem_livros[livro_id]["vezes"] += 1
        
        if not contagem_livros:
            print("Nenhum empréstimo registrado.")
        else:
            # Ordenar por quantidade de empréstimos
            livros_ordenados = sorted(contagem_livros.values(), key=lambda x: x["vezes"], reverse=True)
            
            for i, item in enumerate(livros_ordenados, 1):
                livro = item["livro"]
                vezes = item["vezes"]
                print(f"{i}. {livro.titulo} - {vezes} empréstimo(s)")
        
        self.pausar()
    
    def usuarios_mais_emprestimos(self):
        """Exibe os usuários com mais empréstimos."""
        self.limpar_tela()
        self.exibir_titulo("USUÁRIOS COM MAIS EMPRÉSTIMOS")
        
        # Contar empréstimos por usuário
        contagem_usuarios = {}
        for emprestimo in self.gerenciador.emprestimos:
            usuario_id = emprestimo.usuario.id
            if usuario_id not in contagem_usuarios:
                contagem_usuarios[usuario_id] = {"usuario": emprestimo.usuario, "vezes": 0}
            contagem_usuarios[usuario_id]["vezes"] += 1
        
        if not contagem_usuarios:
            print("Nenhum empréstimo registrado.")
        else:
            # Ordenar por quantidade de empréstimos
            usuarios_ordenados = sorted(contagem_usuarios.values(), key=lambda x: x["vezes"], reverse=True)
            
            for i, item in enumerate(usuarios_ordenados, 1):
                usuario = item["usuario"]
                vezes = item["vezes"]
                print(f"{i}. {usuario.nome} (Matrícula: {usuario.matricula}) - {vezes} empréstimo(s)")
        
        self.pausar()
    
    # =============== EXECUÇÃO PRINCIPAL ===============
    
    def executar(self):
        """Executa o loop principal da aplicação."""
        while True:
            opcao = self.exibir_menu_principal()
            
            if opcao == "1":
                self.menu_livros()
            elif opcao == "2":
                self.menu_usuarios()
            elif opcao == "3":
                self.menu_emprestimos()
            elif opcao == "4":
                self.menu_relatorios()
            elif opcao == "0":
                self.limpar_tela()
                print("\nObrigado por usar o Sistema de Gerenciamento de Biblioteca!")
                print("Até logo!\n")
                break
            else:
                print("Opção inválida!")
                self.pausar()
