from flask import Blueprint, jsonify
from api.models.portfolio.portfolio import Portfolio

portfolio_bp = Blueprint('portfolio_publico', __name__)

@portfolio_bp.route('/portfolio/<int:id>', methods=['GET'])
def ver_portfolio(id):
    try:
        portfolio = Portfolio.obtener_completo(id)
        
        if not portfolio:
            return jsonify({"error": "Portfolio no encontrado"}), 404
            
        return jsonify(portfolio), 200
        
    except Exception as e:
        return jsonify({"error": "Error interno del servidor", "detalle": str(e)}), 500