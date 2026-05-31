from flask import Flask, jsonify, request
from flask_cors import CORS


app = Flask(__name__)
CORS(app, origins=['*'])


# Usuarios válidos
USERS = {
    'admin': 'admin123',
    'usuario': 'pass123'
}


# Catálogo de productos
PRODUCTS = {
    'P001': {'codigo': 'P001', 'nombre': 'Laptop HP 15',
             'precio': 2500.00, 'stock': 15, 'categoria': 'Electrónica'},
    'P002': {'codigo': 'P002', 'nombre': 'Mouse Inalámbrico Logitech',
             'precio': 85.00, 'stock': 40, 'categoria': 'Periféricos'},
    'P003': {'codigo': 'P003', 'nombre': 'Teclado Mecánico Redragon',
             'precio': 180.00, 'stock': 22, 'categoria': 'Periféricos'},
    'P004': {'codigo': 'P004', 'nombre': 'Monitor Samsung 24"',
             'precio': 950.00, 'stock': 8, 'categoria': 'Monitores'},
    'P005': {'codigo': 'P005', 'nombre': 'Auriculares Sony WH-1000XM5',
             'precio': 1200.00, 'stock': 12, 'categoria': 'Audio'},
}


@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')

    if USERS.get(username) == password:
        return jsonify({'success': True, 'user': username})
    return jsonify({'success': False, 'message': 'Credenciales incorrectas'}), 401


@app.route('/api/product/<codigo>', methods=['GET'])
def get_product(codigo):
    product = PRODUCTS.get(codigo.upper())
    if product:
        return jsonify({'success': True, 'product': product})
    return jsonify({'success': False,
                   'message': f'Código {codigo} no encontrado'}), 404


@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    app.run(debug=True)

