from flask import Blueprint, jsonify

from services.database import get_connection

categorias_bp = Blueprint("categorias", __name__)


@categorias_bp.route("/categorias", methods=["GET"])
def listar_categorias():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, nome FROM categorias ORDER BY nome ASC")
    categorias = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify([dict(categoria) for categoria in categorias])
