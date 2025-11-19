"""
Módulo contendo as classes principais do sistema de biblioteca.
"""
from datetime import datetime, timedelta


class Livro:
    """
    Representa um livro na biblioteca.
    
    Atributos:
        id: Identificador único do livro
        titulo: Título do livro
        autor: Autor do livro
        ano: Ano de publicação
        disponivel: Status de disponibilidade
    """
    
    _contador_id = 0
    
    def __init__(self, titulo, autor, ano):
        """
        Inicializa um novo livro.
        
        Args:
            titulo: Título do livro
            autor: Autor do livro
            ano: Ano de publicação
        """
        Livro._contador_id += 1
        self.id = Livro._contador_id
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.disponivel = True
    
    def __str__(self):
        """Retorna representação em string do livro."""
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"ID: {self.id} | {self.titulo} | Autor: {self.autor} | Ano: {self.ano} | Status: {status}"
    
    def emprestar(self):
        """Marca o livro como emprestado."""
        self.disponivel = False
    
    def devolver(self):
        """Marca o livro como disponível."""
        self.disponivel = True


class Usuario:
    """
    Representa um usuário da biblioteca.
    
    Atributos:
        id: Identificador único do usuário
        nome: Nome do usuário
        matricula: Matrícula única do usuário
    """
    
    _contador_id = 0
    
    def __init__(self, nome, matricula):
        """
        Inicializa um novo usuário.
        
        Args:
            nome: Nome do usuário
            matricula: Matrícula do usuário
        """
        Usuario._contador_id += 1
        self.id = Usuario._contador_id
        self.nome = nome
        self.matricula = matricula
    
    def __str__(self):
        """Retorna representação em string do usuário."""
        return f"ID: {self.id} | Nome: {self.nome} | Matrícula: {self.matricula}"


class Emprestimo:
    """
    Representa um empréstimo de livro.
    
    Atributos:
        livro: Objeto Livro emprestado
        usuario: Objeto Usuario que pegou emprestado
        data_emprestimo: Data do empréstimo
        data_devolucao: Data prevista para devolução (14 dias por padrão)
        data_devolucao_real: Data real da devolução (None se não devolvido)
    """
    
    _contador_id = 0
    PRAZO_DIAS = 14  # Prazo padrão de 14 dias
    
    def __init__(self, livro, usuario):
        """
        Inicializa um novo empréstimo.
        
        Args:
            livro: Objeto Livro
            usuario: Objeto Usuario
        """
        Emprestimo._contador_id += 1
        self.id = Emprestimo._contador_id
        self.livro = livro
        self.usuario = usuario
        self.data_emprestimo = datetime.now()
        self.data_devolucao = self.data_emprestimo + timedelta(days=self.PRAZO_DIAS)
        self.data_devolucao_real = None
    
    def __str__(self):
        """Retorna representação em string do empréstimo."""
        status = "Ativo"
        if self.data_devolucao_real:
            status = "Devolvido"
        
        data_empr = self.data_emprestimo.strftime("%d/%m/%Y")
        data_prev = self.data_devolucao.strftime("%d/%m/%Y")
        
        resultado = f"ID: {self.id} | Livro: {self.livro.titulo} | Usuário: {self.usuario.nome} | "
        resultado += f"Empréstimo: {data_empr} | Devolução Prevista: {data_prev} | Status: {status}"
        
        if self.data_devolucao_real:
            data_dev = self.data_devolucao_real.strftime("%d/%m/%Y")
            resultado += f" | Devolvido em: {data_dev}"
        
        return resultado
    
    def esta_atrasado(self):
        """Verifica se o empréstimo está atrasado."""
        if self.data_devolucao_real is None:
            return datetime.now() > self.data_devolucao
        return False
    
    def devolver(self):
        """Marca o empréstimo como devolvido."""
        self.data_devolucao_real = datetime.now()
