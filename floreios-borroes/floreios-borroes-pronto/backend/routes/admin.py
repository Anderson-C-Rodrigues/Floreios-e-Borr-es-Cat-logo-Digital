from decimal import Decimal

from flask import Blueprint, jsonify, request

from models.livro import Livro
from services.database import get_connection

admin_bp = Blueprint("admin", __name__)


def normalizar_livro(livro):
    resultado = dict(livro)
    if isinstance(resultado.get("preco"), Decimal):
        resultado["preco"] = float(resultado["preco"])
    return resultado


def montar_livro(dados):
    return Livro(
        titulo=dados.get("titulo", "").strip(),
        autor=dados.get("autor", "").strip(),
        preco=float(dados.get("preco") or 0),
        estoque=int(dados.get("estoque") or 0),
        isbn=dados.get("isbn", "").strip(),
        editora=dados.get("editora", "").strip(),
        ano_publicacao=int(dados["ano_publicacao"]) if dados.get("ano_publicacao") else None,
        descricao=dados.get("descricao", "").strip(),
        imagem=dados.get("imagem", "").strip(),
        categoria_id=int(dados["categoria_id"]) if dados.get("categoria_id") else None,
    )


@admin_bp.route("/admin/livros", methods=["POST"])
def cadastrar_livro():
    dados = request.get_json() or {}

    try:
        livro = montar_livro(dados)
        livro.validar()
    except (ValueError, TypeError) as erro:
        return jsonify({"erro": str(erro)}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO livros
        (titulo, autor, isbn, editora, ano_publicacao, descricao, preco, estoque, imagem, categoria_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING id, titulo, autor, isbn, editora, ano_publicacao, descricao, preco, estoque, imagem, categoria_id
        """,
        (
            livro.titulo,
            livro.autor,
            livro.isbn or None,
            livro.editora or None,
            livro.ano_publicacao,
            livro.descricao or None,
            livro.preco,
            livro.get_estoque(),
            livro.imagem or None,
            livro.categoria_id,
        ),
    )

    novo_livro = normalizar_livro(cursor.fetchone())

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"mensagem": "Livro cadastrado com sucesso.", "livro": novo_livro}), 201


@admin_bp.route("/admin/livros/<int:livro_id>", methods=["PUT"])
def atualizar_livro(livro_id):
    dados = request.get_json() or {}

    try:
        livro = montar_livro(dados)
        livro.validar()
    except (ValueError, TypeError) as erro:
        return jsonify({"erro": str(erro)}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE livros
        SET
            titulo = %s,
            autor = %s,
            isbn = %s,
            editora = %s,
            ano_publicacao = %s,
            descricao = %s,
            preco = %s,
            estoque = %s,
            imagem = %s,
            categoria_id = %s
        WHERE id = %s
        RETURNING id, titulo, autor, isbn, editora, ano_publicacao, descricao, preco, estoque, imagem, categoria_id
        """,
        (
            livro.titulo,
            livro.autor,
            livro.isbn or None,
            livro.editora or None,
            livro.ano_publicacao,
            livro.descricao or None,
            livro.preco,
            livro.get_estoque(),
            livro.imagem or None,
            livro.categoria_id,
            livro_id,
        ),
    )

    atualizado = cursor.fetchone()

    if not atualizado:
        conn.rollback()
        cursor.close()
        conn.close()
        return jsonify({"erro": "Livro não encontrado."}), 404

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "mensagem": "Livro atualizado com sucesso.",
        "livro": normalizar_livro(atualizado)
    })


@admin_bp.route("/admin/livros/<int:livro_id>", methods=["DELETE"])
def deletar_livro(livro_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM livros WHERE id = %s RETURNING id", (livro_id,))
    deletado = cursor.fetchone()

    if not deletado:
        conn.rollback()
        cursor.close()
        conn.close()
        return jsonify({"erro": "Livro não encontrado."}), 404

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"mensagem": "Livro excluído com sucesso."})
