# Sistema de Gerenciamento de Biblioteca

Um sistema completo de gerenciamento de biblioteca desenvolvido em Python 3, com todas as funcionalidades obrigatórias e adicionais implementadas.

## 📋 Características

### Entidades Principais

1. **Livro**
   - Título
   - Autor
   - Ano de publicação
   - Status de disponibilidade

2. **Usuário**
   - Nome
   - Matrícula (identificador único)

3. **Empréstimo**
   - Livro emprestado
   - Usuário
   - Data do empréstimo
   - Data prevista de devolução (14 dias)
   - Data real de devolução

### Funcionalidades Obrigatórias

- ✅ Listar livros cadastrados
- ✅ Cadastrar novo livro
- ✅ Editar informações de livro
- ✅ Remover livro
- ✅ Cadastrar usuários
- ✅ Listar usuários cadastrados
- ✅ Listar livros emprestados por usuário
- ✅ Realizar empréstimo de livro
- ✅ Devolver livro
- ✅ Bloquear empréstimo se livro não estiver disponível

### Funcionalidades Adicionais

- ✅ Histórico completo de empréstimos por usuário
- ✅ Controle de prazo de devolução (14 dias)
- ✅ Identificação de empréstimos atrasados
- ✅ Relatórios gerais da biblioteca
- ✅ Estatísticas de livros mais emprestados
- ✅ Estatísticas de usuários com mais empréstimos

## 🗂️ Estrutura do Projeto

```
biblioteca/
├── models.py          # Classes: Livro, Usuario, Emprestimo
├── gerenciador.py     # Classe gerenciadora (lógica da aplicação)
├── interface.py       # Interface com o usuário (menus)
├── main.py           # Ponto de entrada principal
├── demo.py           # Script com dados de demonstração
└── README.md         # Este arquivo
```

## 📦 Requisitos

- Python 3.6+
- Apenas bibliotecas nativas da linguagem Python

## 🚀 Como Executar

### Modo Normal
```bash
python main.py
```

### Modo Demonstração (com dados pré-carregados)
```bash
python demo.py
```

## 📖 Como Usar

### Menu Principal

O sistema apresenta um menu principal com as seguintes opções:

1. **Gerenciar Livros** - Submenu para operações com livros
2. **Gerenciar Usuários** - Submenu para operações com usuários
3. **Gerenciar Empréstimos** - Submenu para operações de empréstimos
4. **Relatórios** - Visualizar estatísticas da biblioteca
0. **Sair** - Encerrar o programa

### Gerenciar Livros

#### 1. Listar todos os livros
Exibe todos os livros cadastrados com status de disponibilidade.

#### 2. Listar livros disponíveis
Mostra apenas os livros que estão disponíveis para empréstimo.

#### 3. Cadastrar novo livro
Solicita:
- Título do livro
- Autor
- Ano de publicação

#### 4. Editar livro
Permite modificar informações de um livro existente (título, autor, ano).

#### 5. Remover livro
Remove um livro do cadastro (não permite remover livro com empréstimo ativo).

### Gerenciar Usuários

#### 1. Listar todos os usuários
Exibe todos os usuários cadastrados.

#### 2. Cadastrar novo usuário
Cria um novo usuário com:
- Nome completo
- Matrícula (deve ser única)

#### 3. Listar empréstimos de um usuário
Mostra todo o histórico de empréstimos de um usuário específico.

### Gerenciar Empréstimos

#### 1. Listar empréstimos ativos
Mostra todos os empréstimos não devolvidos.

#### 2. Realizar empréstimo
Permite emprestar um livro a um usuário:
- Lista livros disponíveis
- Seleciona o livro pelo ID
- Seleciona o usuário pelo ID
- Registra o empréstimo

#### 3. Devolver livro
Realiza a devolução de um livro emprestado:
- Lista empréstimos ativos
- Registra a devolução
- Marca o livro como disponível

#### 4. Listar empréstimos atrasados
Mostra todos os empréstimos que ultrapassaram o prazo de 14 dias.

### Relatórios

#### 1. Resumo geral da biblioteca
Exibe:
- Total de livros
- Livros disponíveis
- Livros emprestados
- Total de usuários
- Empréstimos ativos
- Empréstimos no histórico
- Empréstimos atrasados

#### 2. Livros mais emprestados
Rankings dos livros mais solicitados.

#### 3. Usuários com mais empréstimos
Rankings dos usuários mais ativos.

## 💾 Armazenamento de Dados

O sistema armazena todos os dados **em memória** (listas Python). Quando o programa é encerrado, todos os dados são perdidos. Isso é proposital conforme as especificações do projeto.

Para teste rápido, use `demo.py` que pré-carrega dados de exemplo.

## 🔍 Exemplos de Uso

### Criar um Livro
1. Menu Principal → Opção 1 (Gerenciar Livros)
2. Submenu → Opção 3 (Cadastrar novo livro)
3. Informar título, autor e ano

### Emprestar um Livro
1. Menu Principal → Opção 3 (Gerenciar Empréstimos)
2. Submenu → Opção 2 (Realizar empréstimo)
3. Selecionar livro disponível
4. Selecionar usuário
5. Empréstimo registrado

### Devolver um Livro
1. Menu Principal → Opção 3 (Gerenciar Empréstimos)
2. Submenu → Opção 3 (Devolver livro)
3. Selecionar empréstimo ativo
4. Devolução registrada

## 📋 Tratamento de Erros

O sistema valida todas as entradas e apresenta mensagens de erro claras:

- ❌ Livro não encontrado
- ❌ Usuário não encontrado
- ❌ Matrícula duplicada
- ❌ Livro não disponível
- ❌ Empréstimo ativo do livro (ao remover)
- ❌ Valores inválidos (ano negativo, letras em vez de números, etc.)

## 🏗️ Arquitetura

### models.py
Define as três classes principais:
- `Livro`: Representa um livro com ID auto-incrementado
- `Usuario`: Representa um usuário com ID auto-incrementado
- `Emprestimo`: Registra um empréstimo com datas e status

### gerenciador.py
`GerenciadorBiblioteca` centraliza toda a lógica de negócio:
- Gerenciamento de listas em memória
- Operações CRUD para livros e usuários
- Controle de empréstimos e devoluções
- Validações de regras de negócio

### interface.py
`InterfaceBiblioteca` gerencia a interação com o usuário:
- Menus navegáveis
- Input/output formatado
- Limpeza de tela
- Tratamento de exceções

## 🎯 Boas Práticas Implementadas

✅ **Nomenclatura Clara**: Nomes descritivos para classes, métodos e variáveis  
✅ **Documentação**: Docstrings em português para todas as classes e métodos  
✅ **Modularização**: Separação clara de responsabilidades  
✅ **Tratamento de Erros**: Validações e exceções apropriadas  
✅ **Iteração com Loops**: Uso de for loops em listas e while loops em menus  
✅ **Condicionais**: Condições claras para cada operação  
✅ **Sem Dependências Externas**: Apenas bibliotecas nativas (datetime, os)  
✅ **IDs Auto-incrementados**: Usando classe variável de contadores  
✅ **Datas com datetime**: Controle de prazos com datetime e timedelta  

## 📝 Exemplo de Execução com Demo

```
SISTEMA DE GERENCIAMENTO DE BIBLIOTECA

Deseja carregar dados de demonstração? (s/n): s

Carregando dados de demonstração...
✓ Dados de demonstração carregados com sucesso!

Dados carregados:
  - 6 livros
  - 5 usuários
  - 3 empréstimos realizados

[Menu Principal]
1. Gerenciar Livros
2. Gerenciar Usuários
3. Gerenciar Empréstimos
4. Relatórios
0. Sair

Escolha uma opção: 1
```

## 🔧 Desenvolvimento Futuro

Possíveis extensões (não implementadas):
- Persistência em arquivo JSON ou banco de dados
- Interface web com Django/Flask
- Multas por atraso
- Renovação de empréstimos
- Sistema de reservas
- Categorias de livros
- Avaliações/Reviews

## 👨‍💻 Autor

Sistema desenvolvido como projeto educacional em Python 3.

## 📄 Licença

Este projeto é de código aberto e livre para uso educacional.
