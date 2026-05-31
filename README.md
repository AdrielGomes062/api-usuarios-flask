# API de Usuários com Flask e SQLite

Projeto desenvolvido para praticar conceitos de Backend utilizando Python, Flask e SQLite.

## Funcionalidades

* Criar usuários
* Listar usuários
* Atualizar usuários
* Deletar usuários

## Tecnologias utilizadas

* Python
* Flask
* SQLite
* Postman

## Estrutura do projeto

```text
Sistema-Usuarios-API/
│
├── app.py
├── database.py
├── models.py
├── requirements.txt
└── README.md
```

## Como executar

1. Instale o Flask:

```bash
pip install flask
```

2. Execute a aplicação:

```bash
python app.py
```

3. Acesse:

```text
http://127.0.0.1:5000
```

## Endpoints

### Criar usuário

POST /usuarios

### Listar usuários

GET /usuarios

### Atualizar usuário

PUT /usuarios/<id>

### Deletar usuário

DELETE /usuarios/<id>

## Autor

Adriel Gomes
