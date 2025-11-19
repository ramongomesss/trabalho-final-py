"""
Script de testes automatizados para o Sistema de Gerenciamento de Biblioteca.
Valida todas as funcionalidades obrigatórias e adicionais.
"""
import sys
from gerenciador import GerenciadorBiblioteca
from models import Livro, Usuario, Emprestimo


class TesterBiblioteca:
    """Classe para testes automatizados."""
    
    def __init__(self):
        """Inicializa o testador."""
        self.gerenciador = GerenciadorBiblioteca()
        self.testes_passados = 0
        self.testes_falhados = 0
    
    def teste(self, nome, condicao):
        """
        Executa um teste e registra o resultado.
        
        Args:
            nome: Nome do teste
            condicao: Condição que deve ser True
        """
        if condicao:
            print(f"✓ {nome}")
            self.testes_passados += 1
        else:
            print(f"✗ {nome}")
            self.testes_falhados += 1
    
    def executar_testes(self):
        """Executa todos os testes."""
        print("\n" + "=" * 70)
        print("  TESTES DO SISTEMA DE GERENCIAMENTO DE BIBLIOTECA".center(70))
        print("=" * 70 + "\n")
        
        self.testar_livros()
        self.testar_usuarios()
        self.testar_emprestimos()
        self.testar_funcionalidades_adicionais()
        
        self.exibir_resultado()
    
    def testar_livros(self):
        """Testa funcionalidades de livros."""
        print("[LIVROS] - GERENCIAMENTO DE LIVROS")
        print("-" * 70)
        
        # Cadastrar livro
        livro1 = self.gerenciador.adicionar_livro("Clean Code", "Robert Martin", 2008)
        self.teste("Cadastrar livro com sucesso", livro1 is not None and livro1.id == 1)
        self.teste("Livro inicia como disponível", livro1.disponivel is True)
        
        # Listar livros
        livros = self.gerenciador.listar_livros()
        self.teste("Listar livros retorna lista", isinstance(livros, list))
        self.teste("Livro cadastrado está na lista", len(livros) == 1)
        
        # Cadastrar segundo livro
        livro2 = self.gerenciador.adicionar_livro("Design Patterns", "Gang of Four", 1994)
        self.teste("Cadastrar segundo livro", livro2 is not None and livro2.id == 2)
        
        # Listar livros disponíveis
        disponiveis = self.gerenciador.listar_livros_disponiveis()
        self.teste("Listar livros disponíveis retorna 2", len(disponiveis) == 2)
        
        # Buscar livro por ID
        encontrado = self.gerenciador.buscar_livro_por_id(1)
        self.teste("Buscar livro por ID com sucesso", encontrado is not None and encontrado.titulo == "Clean Code")
        
        # Buscar livro inexistente
        nao_encontrado = self.gerenciador.buscar_livro_por_id(999)
        self.teste("Buscar livro inexistente retorna None", nao_encontrado is None)
        
        # Editar livro
        resultado = self.gerenciador.editar_livro(1, "Clean Code 2ª Ed", "Robert C. Martin", 2009)
        self.teste("Editar livro com sucesso", resultado is True)
        
        editado = self.gerenciador.buscar_livro_por_id(1)
        self.teste("Alterações do livro refletem corretamente", editado.titulo == "Clean Code 2ª Ed")
        
        # Remover livro
        resultado = self.gerenciador.remover_livro(2)
        self.teste("Remover livro com sucesso", resultado is True)
        self.teste("Livro removido sai da lista", len(self.gerenciador.listar_livros()) == 1)
        
        # Emprestar livro
        livro1.emprestar()
        self.teste("Livro emprestado marca como indisponível", livro1.disponivel is False)
        
        # Devolver livro
        livro1.devolver()
        self.teste("Livro devolvido marca como disponível", livro1.disponivel is True)
        
        print()
    
    def testar_usuarios(self):
        """Testa funcionalidades de usuários."""
        print("[USUARIOS] - GERENCIAMENTO DE USUÁRIOS")
        print("-" * 70)
        
        # Cadastrar usuário
        usuario1 = self.gerenciador.adicionar_usuario("João Silva", "MAT001")
        self.teste("Cadastrar usuário com sucesso", usuario1 is not None and usuario1.id == 1)
        
        # Listar usuários
        usuarios = self.gerenciador.listar_usuarios()
        self.teste("Listar usuários retorna lista", isinstance(usuarios, list))
        self.teste("Usuário cadastrado está na lista", len(usuarios) == 1)
        
        # Cadastrar segundo usuário
        usuario2 = self.gerenciador.adicionar_usuario("Maria Santos", "MAT002")
        self.teste("Cadastrar segundo usuário", usuario2 is not None and usuario2.id == 2)
        
        # Tentar cadastrar usuário com matrícula duplicada
        usuario_dup = self.gerenciador.adicionar_usuario("Outro Usuário", "MAT001")
        self.teste("Bloquear matrícula duplicada", usuario_dup is None)
        
        # Buscar usuário por ID
        encontrado = self.gerenciador.buscar_usuario_por_id(1)
        self.teste("Buscar usuário por ID com sucesso", encontrado is not None and encontrado.nome == "João Silva")
        
        # Buscar usuário inexistente
        nao_encontrado = self.gerenciador.buscar_usuario_por_id(999)
        self.teste("Buscar usuário inexistente retorna None", nao_encontrado is None)
        
        # Buscar usuário por matrícula
        encontrado = self.gerenciador.buscar_usuario_por_matricula("MAT002")
        self.teste("Buscar usuário por matrícula com sucesso", encontrado is not None and encontrado.nome == "Maria Santos")
        
        # Buscar matrícula inexistente
        nao_encontrado = self.gerenciador.buscar_usuario_por_matricula("MAT999")
        self.teste("Buscar matrícula inexistente retorna None", nao_encontrado is None)
        
        print()
    
    def testar_emprestimos(self):
        """Testa funcionalidades de empréstimos."""
        print("[EMPRESTIMOS] - GERENCIAMENTO DE EMPRÉSTIMOS")
        print("-" * 70)
        
        # Preparar dados
        livro = self.gerenciador.adicionar_livro("The Pragmatic Programmer", "Hunt & Thomas", 1999)
        usuario = self.gerenciador.adicionar_usuario("Pedro Oliveira", "MAT003")
        
        # Realizar empréstimo
        emprestimo = self.gerenciador.realizar_emprestimo(livro.id, usuario.id)
        self.teste("Realizar empréstimo com sucesso", emprestimo is not None and emprestimo.id == 1)
        self.teste("Livro marcado como indisponível após empréstimo", livro.disponivel is False)
        self.teste("Empréstimo tem data de empréstimo", emprestimo.data_emprestimo is not None)
        self.teste("Empréstimo tem data de devolução prevista", emprestimo.data_devolucao is not None)
        self.teste("Empréstimo inicia sem devolução real", emprestimo.data_devolucao_real is None)
        
        # Tentar emprestar livro já emprestado
        emprestimo2 = self.gerenciador.realizar_emprestimo(livro.id, usuario.id)
        self.teste("Bloquear empréstimo de livro indisponível", emprestimo2 is None)
        
        # Tentar emprestar com livro/usuário inexistente
        emprestimo_inv1 = self.gerenciador.realizar_emprestimo(999, usuario.id)
        self.teste("Bloquear empréstimo com livro inexistente", emprestimo_inv1 is None)
        
        emprestimo_inv2 = self.gerenciador.realizar_emprestimo(livro.id, 999)
        self.teste("Bloquear empréstimo com usuário inexistente", emprestimo_inv2 is None)
        
        # Listar empréstimos ativos
        ativos = self.gerenciador.listar_emprestimos_ativo()
        self.teste("Listar empréstimos ativos retorna 1", len(ativos) == 1)
        
        # Buscar empréstimo por ID
        encontrado = self.gerenciador.buscar_emprestimo_por_id(emprestimo.id)
        self.teste("Buscar empréstimo por ID com sucesso", encontrado is not None)
        
        # Devolver empréstimo
        resultado = self.gerenciador.devolver_emprestimo(emprestimo.id)
        self.teste("Devolver empréstimo com sucesso", resultado is True)
        self.teste("Livro marcado como disponível após devolução", livro.disponivel is True)
        self.teste("Data de devolução real é registrada", emprestimo.data_devolucao_real is not None)
        
        # Verificar que empréstimo não está mais ativo
        ativos_depois = self.gerenciador.listar_emprestimos_ativo()
        self.teste("Empréstimo devolvido não aparece em ativos", len(ativos_depois) == 0)
        
        # Listar empréstimos de usuário
        emprestimos_usuario = self.gerenciador.listar_emprestimos_usuario(usuario.id)
        self.teste("Listar empréstimos de usuário retorna histórico", len(emprestimos_usuario) == 1)
        
        # Listar empréstimos ativos de usuário
        ativos_usuario = self.gerenciador.listar_emprestimos_ativos_usuario(usuario.id)
        self.teste("Listar empréstimos ativos de usuário retorna 0", len(ativos_usuario) == 0)
        
        print()
    
    def testar_funcionalidades_adicionais(self):
        """Testa funcionalidades adicionais."""
        print("[ADICIONAIS] - FUNCIONALIDADES ADICIONAIS")
        print("-" * 70)
        
        # Preparar dados
        livro1 = self.gerenciador.adicionar_livro("Livro 1", "Autor 1", 2020)
        livro2 = self.gerenciador.adicionar_livro("Livro 2", "Autor 2", 2020)
        usuario = self.gerenciador.adicionar_usuario("Ana Costa", "MAT004")
        
        # Realizar múltiplos empréstimos do mesmo livro (sequencial)
        emp1 = self.gerenciador.realizar_emprestimo(livro1.id, usuario.id)
        self.gerenciador.devolver_emprestimo(emp1.id)
        
        emp2 = self.gerenciador.realizar_emprestimo(livro1.id, usuario.id)
        self.gerenciador.devolver_emprestimo(emp2.id)
        
        # Testar prazo de 14 dias
        self.teste("Empréstimo tem prazo de 14 dias", 
                  (emp1.data_devolucao - emp1.data_emprestimo).days == 14)
        
        # Testar histórico completo
        historico = self.gerenciador.listar_emprestimos_usuario(usuario.id)
        self.teste("Histórico contém 2 empréstimos", len(historico) == 2)
        
        # Testar status de atrasado (ainda não atrasado, acaba de devolver)
        atrasados = self.gerenciador.listar_emprestimos_atrasados()
        self.teste("Devoluções recentes não aparecem como atrasadas", len(atrasados) == 0)
        
        # Testar IDs auto-incrementados
        livro3 = self.gerenciador.adicionar_livro("Livro 3", "Autor 3", 2020)
        self.teste("IDs de livro são auto-incrementados", livro3.id > livro2.id)
        
        usuario2 = self.gerenciador.adicionar_usuario("Carlos Ferreira", "MAT005")
        self.teste("IDs de usuário são auto-incrementados", usuario2.id > usuario.id)
        
        print()
    
    def exibir_resultado(self):
        """Exibe o resultado final dos testes."""
        total = self.testes_passados + self.testes_falhados
        percentual = (self.testes_passados / total * 100) if total > 0 else 0
        
        print("=" * 70)
        print(f"\nRESULTADO DOS TESTES")
        print(f"   Total: {total} testes")
        print(f"   [PASSOU] Passados: {self.testes_passados}")
        print(f"   [FALHOU] Falhados: {self.testes_falhados}")
        print(f"   Taxa de Sucesso: {percentual:.1f}%")
        
        if self.testes_falhados == 0:
            print(f"\nTODOS OS TESTES PASSARAM COM SUCESSO!")
        else:
            print(f"\n{self.testes_falhados} teste(s) falharam.")
        
        print("\n" + "=" * 70 + "\n")
        
        return self.testes_falhados == 0


def main():
    """Função principal."""
    testador = TesterBiblioteca()
    sucesso = testador.executar_testes()
    
    # Retorna código de saída apropriado
    sys.exit(0 if sucesso else 1)


if __name__ == "__main__":
    main()
