from decimal import Decimal

from flask import Blueprint, jsonify, request

from services.database import get_connection

livros_bp = Blueprint("livros", __name__)


def normalizar_livro(livro):
    if not livro:
        return None

    resultado = dict(livro)

    if isinstance(resultado.get("preco"), Decimal):
        resultado["preco"] = float(resultado["preco"])

    return resultado


@livros_bp.route("/livros", methods=["GET"])
def listar_livros():
    busca = request.args.get("busca", "").strip()
    categoria = request.args.get("categoria", "").strip()

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        SELECT
            l.id,
            l.titulo,
            l.autor,
            l.isbn,
            l.editora,
            l.ano_publicacao,
            l.descricao,
            l.preco,
            l.estoque,
            l.imagem,
            l.categoria_id,
            c.nome AS categoria
        FROM livros l
        LEFT JOIN categorias c ON l.categoria_id = c.id
        WHERE 1=1
    """

    params = []

    if busca:
        sql += " AND (l.titulo ILIKE %s OR l.autor ILIKE %s OR c.nome ILIKE %s)"
        termo = f"%{busca}%"
        params.extend([termo, termo, termo])

    if categoria:
        sql += " AND c.nome ILIKE %s"
        params.append(categoria)

    sql += " ORDER BY l.titulo ASC"

    cursor.execute(sql, params)
    livros = [normalizar_livro(livro) for livro in cursor.fetchall()]

    cursor.close()
    conn.close()

    return jsonify(livros)


@livros_bp.route("/livros/<int:livro_id>", methods=["GET"])
def buscar_livro(livro_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            l.id,
            l.titulo,
            l.autor,
            l.isbn,
            l.editora,
            l.ano_publicacao,
            l.descricao,
            l.preco,
            l.estoque,
            l.imagem,
            l.categoria_id,
            c.nome AS categoria
        FROM livros l
        LEFT JOIN categorias c ON l.categoria_id = c.id
        WHERE l.id = %s
        """,
        (livro_id,),
    )

    livro = normalizar_livro(cursor.fetchone())

    cursor.close()
    conn.close()

    if not livro:
        return jsonify({"erro": "Livro não encontrado."}), 404

    return jsonify(livro)
