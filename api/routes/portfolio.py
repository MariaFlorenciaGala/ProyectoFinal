from flask import Blueprint, jsonify
from api.models.portfolio.portfolio import Portfolio
from api.utils.excepciones_modelos import IdInexistenteError

portfolio_bp = Blueprint('portfolio_publico', __name__)

@portfolio_bp.route('/portfolio/<int:id>', methods=['GET'])
def ver_portfolio(id):
    portfolio = Portfolio.obtener_completo(id)    
    if not portfolio:    
        raise IdInexistenteError("Usuario", id)
    return jsonify(portfolio), 200