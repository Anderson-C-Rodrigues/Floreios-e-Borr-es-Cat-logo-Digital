from flask import Blueprint, jsonify, request

from services.database import get_connection

usuarios_bp = Blueprint("usuarios", __name__)


@usuarios_bp.route("/login", methods=["POST"])
def login():
    dados = request.get_json() or {}
    email = dados.get("email", "").strip()
    senha = dados.get("senha", "").strip()

    if not email or not senha:
        return jsonify({"success": False, "erro": "E-mail e senha são obrigatórios."}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, nome, email, tipo
        FROM usuarios
        WHERE email = %s AND senha = %s AND tipo = 'admin'
        """,
        (email, senha),
    )

    usuario = cursor.fetchone()

    cursor.close()
    conn.close()

    if not usuario:
        return jsonify({"success": False, "erro": "Login inválido."}), 401

    return jsonify({
        "success": True,
        "usuario": dict(usuario),
        "mensagem": "Login realizado com sucesso."
    })
