import sqlite3

def conectar():
    return sqlite3.connect("usuarios.db")


def criar_usuario(nome, email):
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
            (nome, email)
        )

        conn.commit()

        return {"mensagem": "Usuário criado com sucesso"}

    except:
        return {"erro": "Email já existe"}

    finally:
        conn.close()


def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()

    conn.close()

    return usuarios


def atualizar_usuario(id, nome, email):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE usuarios SET nome = ?, email = ? WHERE id = ?",
        (nome, email, id)
    )

    conn.commit()
    conn.close()

    return {"mensagem": "Usuário atualizado com sucesso"}


def deletar_usuario(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM usuarios WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return {"mensagem": "Usuário deletado com sucesso"}