"""
Módulo com a classe gerenciadora da biblioteca.
"""
from models import Livro, Usuario, Emprestimo


class GerenciadorBiblioteca:
    """
    Gerencia todos os dados e operações da biblioteca.
    
    Mantém listas em memória de:
        - livros: Lista de objetos Livro
        - usuarios: Lista de objetos Usuario
        - emprestimos: Lista de objetos Emprestimo
    """
    
    def __init__(self):
        """Inicializa o gerenciador com listas vazias."""
        self.livros = []
        self.usuarios = []
        self.emprestimos = []
    
    # =============== OPERAÇÕES COM LIVROS ===============
    
    def adicionar_livro(self, titulo, autor, ano):
        """
        Adiciona um novo livro à biblioteca.
        
        Args:
            titulo: Título do livro
            autor: Autor do livro
            ano: Ano de publicação
            
        Returns:
            Objeto Livro criado
        """
        livro = Livro(titulo, autor, ano)
        self.livros.append(livro)
        return livro
    
    def listar_livros(self):
        """
        Retorna lista de todos os livros.
        
        Returns:
            Lista de objetos Livro
        """
        return self.livros
    
    def listar_livros_disponiveis(self):
        """
        Retorna lista de livros disponíveis.
        
        Returns:
            Lista de objetos Livro disponíveis
        """
        return [livro for livro in self.livros if livro.disponivel]
    
    def buscar_livro_por_id(self, livro_id):
        """
        Busca um livro pelo ID.
        
        Args:
            livro_id: ID do livro
            
        Returns:
            Objeto Livro ou None se não encontrado
        """
        for livro in self.livros:
            if livro.id == livro_id:
                return livro
        return None
    
    def editar_livro(self, livro_id, titulo=None, autor=None, ano=None):
        """
        Edita informações de um livro.
        
        Args:
            livro_id: ID do livro a editar
            titulo: Novo título (opcional)
            autor: Novo autor (opcional)
            ano: Novo ano (opcional)
            
        Returns:
            True se editado com sucesso, False caso contrário
        """
        livro = self.buscar_livro_por_id(livro_id)
        if not livro:
            return False
        
        if titulo is not None:
            livro.titulo = titulo
        if autor is not None:
            livro.autor = autor
        if ano is not None:
            livro.ano = ano
        
        return True
    
    def remover_livro(self, livro_id):
        """
        Remove um livro da biblioteca.
        
        Args:
            livro_id: ID do livro a remover
            
        Returns:
            True se removido com sucesso, False caso contrário
        """
        livro = self.buscar_livro_por_id(livro_id)
        if not livro:
            return False
        
        # Verifica se há empréstimos ativos do livro
        for emprestimo in self.emprestimos:
            if emprestimo.livro.id == livro_id and emprestimo.data_devolucao_real is None:
                return False
        
        self.livros.remove(livro)
        return True
    
    # =============== OPERAÇÕES COM USUÁRIOS ===============
    
    def adicionar_usuario(self, nome, matricula):
        """
        Adiciona um novo usuário à biblioteca.
        
        Args:
            nome: Nome do usuário
            matricula: Matrícula do usuário
            
        Returns:
            Objeto Usuario criado ou None se matrícula duplicada
        """
        # Verifica duplicação de matrícula
        for usuario in self.usuarios:
            if usuario.matricula == matricula:
                return None
        
        usuario = Usuario(nome, matricula)
        self.usuarios.append(usuario)
        return usuario
    
    def listar_usuarios(self):
        """
        Retorna lista de todos os usuários.
        
        Returns:
            Lista de objetos Usuario
        """
        return self.usuarios
    
    def buscar_usuario_por_id(self, usuario_id):
        """
        Busca um usuário pelo ID.
        
        Args:
            usuario_id: ID do usuário
            
        Returns:
            Objeto Usuario ou None se não encontrado
        """
        for usuario in self.usuarios:
            if usuario.id == usuario_id:
                return usuario
        return None
    
    def buscar_usuario_por_matricula(self, matricula):
        """
        Busca um usuário pela matrícula.
        
        Args:
            matricula: Matrícula do usuário
            
        Returns:
            Objeto Usuario ou None se não encontrado
        """
        for usuario in self.usuarios:
            if usuario.matricula == matricula:
                return usuario
        return None
    
    # =============== OPERAÇÕES COM EMPRÉSTIMOS ===============
    
    def realizar_emprestimo(self, livro_id, usuario_id):
        """
        Realiza um empréstimo de livro.
        
        Args:
            livro_id: ID do livro
            usuario_id: ID do usuário
            
        Returns:
            Objeto Emprestimo se bem-sucedido, None caso contrário
        """
        livro = self.buscar_livro_por_id(livro_id)
        usuario = self.buscar_usuario_por_id(usuario_id)
        
        if not livro or not usuario:
            return None
        
        if not livro.disponivel:
            return None
        
        livro.emprestar()
        emprestimo = Emprestimo(livro, usuario)
        self.emprestimos.append(emprestimo)
        return emprestimo
    
    def devolver_emprestimo(self, emprestimo_id):
        """
        Realiza a devolução de um empréstimo.
        
        Args:
            emprestimo_id: ID do empréstimo
            
        Returns:
            True se devolvido com sucesso, False caso contrário
        """
        for emprestimo in self.emprestimos:
            if emprestimo.id == emprestimo_id and emprestimo.data_devolucao_real is None:
                emprestimo.devolver()
                emprestimo.livro.devolver()
                return True
        return False
    
    def listar_emprestimos_ativo(self):
        """
        Retorna lista de empréstimos ativos (não devolvidos).
        
        Returns:
            Lista de objetos Emprestimo ativos
        """
        return [emp for emp in self.emprestimos if emp.data_devolucao_real is None]
    
    def listar_emprestimos_usuario(self, usuario_id):
        """
        Lista todos os empréstimos de um usuário.
        
        Args:
            usuario_id: ID do usuário
            
        Returns:
            Lista de objetos Emprestimo do usuário
        """
        return [emp for emp in self.emprestimos if emp.usuario.id == usuario_id]
    
    def listar_emprestimos_ativos_usuario(self, usuario_id):
        """
        Lista empréstimos ativos de um usuário.
        
        Args:
            usuario_id: ID do usuário
            
        Returns:
            Lista de objetos Emprestimo ativos do usuário
        """
        return [emp for emp in self.emprestimos 
                if emp.usuario.id == usuario_id and emp.data_devolucao_real is None]
    
    def buscar_emprestimo_por_id(self, emprestimo_id):
        """
        Busca um empréstimo pelo ID.
        
        Args:
            emprestimo_id: ID do empréstimo
            
        Returns:
            Objeto Emprestimo ou None se não encontrado
        """
        for emprestimo in self.emprestimos:
            if emprestimo.id == emprestimo_id:
                return emprestimo
        return None
    
    def listar_emprestimos_atrasados(self):
        """
        Retorna lista de empréstimos atrasados.
        
        Returns:
            Lista de objetos Emprestimo atrasados
        """
        return [emp for emp in self.emprestimos if emp.esta_atrasado()]
