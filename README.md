# 🏍️ Projeto Giro — Gestão de Oficina

## Sobre o projeto

Sistema web desenvolvido como projeto acadêmico colaborativo, voltado à gestão básica de uma oficina de motocicletas.

O projeto representa uma das primeiras experiências práticas no desenvolvimento de aplicações web com Python, integração com banco de dados e construção de interfaces.

## Funcionalidades

- Cadastro e consulta de clientes.
- Cadastro e consulta de motocicletas.
- Criação e consulta de ordens de serviço.
- Armazenamento de informações em banco de dados SQLite.
- Inicialização automática das tabelas.

## Interface do sistema

### Tela inicial
![Tela inicial](docs/inicio.jpeg)

### Cadastro de clientes
![Cadastro de clientes](docs/cadastro-cliente.jpeg)

### Cadastro de motocicletas
![Cadastro de motocicletas](docs/cadastro-motos.jpeg)

### Ordem de serviço
![Ordem de serviço](docs/ordem-servico.jpeg)

## Tecnologias utilizadas

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Git e GitHub
- Gunicorn
- Render

## Estrutura do projeto

- `app.py` — Aplicação principal e rotas.
- `criar_banco.py` — Inicialização do banco de dados.
- `templates/` — Interfaces HTML.
- `static/` — Recursos visuais.
- `requirements.txt` — Dependências.
- `.gitignore` — Controle de arquivos versionados.

## Instalação e execução

Clone o repositório:

    git clone https://github.com/Geh-Oneg/projeto_giro.git
    cd projeto_giro

Crie um ambiente virtual:

    python -m venv .venv

Ative o ambiente virtual no Windows:

    .\.venv\Scripts\Activate.ps1

Instale as dependências:

    python -m pip install -r requirements.txt

Execute a aplicação:

    python app.py

Acesse no navegador:

    http://127.0.0.1:5000

O banco de dados será criado automaticamente na primeira execução.

## Aprendizados

- Desenvolvimento de aplicações web com Flask.
- Integração entre frontend, backend e banco de dados.
- Manipulação de formulários HTML.
- Consultas SQL parametrizadas.
- Desenvolvimento colaborativo.
- Versionamento de código.
- Hospedagem de aplicações web.

## Limitações

Este projeto possui finalidade acadêmica e demonstrativa. Não implementa autenticação de usuários, controle de permissões ou todos os mecanismos de segurança necessários para utilização em produção.

Utilize exclusivamente dados fictícios.

## Histórico

Desenvolvido inicialmente em equipe durante atividades acadêmicas e posteriormente revisado para organização, documentação e disponibilização como portfólio de estudos.