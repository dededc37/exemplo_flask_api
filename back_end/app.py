from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Habilita o CORS para aceitar requisições do seu front-end

# --- Nosso Banco de Dados Falso (Fake DB) ---
# É uma lista de dicionários, onde cada dicionário representa um usuário.
# Vamos começar com um usuário já cadastrado para facilitar os testes.
users_db = [
    {
        "id": 1,
        "name": "Fulano de Tal",
        "email": "fulano@email.com",
        "password": "senha123"
    }
]
# Variável para controlar o próximo ID de usuário a ser criado
next_user_id = 2
# ----------------------------------------------------

# O decorator @app.route define a URL e o método HTTP que vão acionar essa função.
# Neste caso, quando uma requisição POST for feita para /api/registrar, a função registrar() será executada.
@app.route('/api/registrar', methods=['POST'])
def registrar():
    global next_user_id # Usamos 'global' para modificar a variável que está fora da função
    data = request.json
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    # 1. Validação básica dos dados recebidos
    if not name or not email or not password:
        return jsonify({'message': 'Dados incompletos. Nome, email e senha são obrigatórios.'}), 400

    # 2. Verificar se o e-mail já existe no nosso "banco de dados"
    for user in users_db:
        if user['email'] == email:
            return jsonify({'message': 'Este e-mail já está em uso.'}), 409 # 409 Conflict é um bom status para isso

    # 3. Se tudo estiver certo, criamos o novo usuário
    new_user = {
        "id": next_user_id,
        "name": name,
        "email": email,
        # IMPORTANTE: Em uma aplicação real, NUNCA guarde a senha em texto puro.
        # Você deveria "hashear" a senha antes de salvar.
        "password": password
    }
    
    # 4. Adicionamos o novo usuário à nossa lista
    users_db.append(new_user)
    next_user_id += 1 # Incrementa o ID para o próximo registro
    
    print("Usuário registrado com sucesso:", new_user)
    print("Estado atual do DB:", users_db)

    # Retornamos uma resposta de sucesso, sem a senha
    return jsonify({
        'message': 'Usuário registrado com sucesso',
        'user': {
            'id': new_user['id'],
            'name': new_user['name'],
            'email': new_user['email']
        }
    }), 201 # 201 Created é o status correto para criação de um recurso

# O decorator @app.route define que esta função será chamada quando uma requisição POST for feita para /api/login.
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'message': 'Email e senha são obrigatórios.'}), 400

    # 1. Procurar o usuário pelo email na nossa lista
    user_found = None
    for user in users_db:
        if user['email'] == email:
            user_found = user
            break # Encontramos o usuário, podemos parar o loop

    # 2. Se o usuário foi encontrado, verificar se a senha bate
    if user_found and user_found['password'] == password:
        # Login bem-sucedido
        print(f"Login bem-sucedido para o usuário: {email}")
        return jsonify({
            'message': 'Login realizado com sucesso',
            'token': 'fake-jwt-token-for-user-id-' + str(user_found['id']), # Geramos um token falso
            'user': {
                'name': user_found['name'],
                'email': user_found['email']
            }
        }), 200
    else:
        # Se o usuário não foi encontrado ou a senha está incorreta
        print(f"Tentativa de login falhou para o email: {email}")
        return jsonify({'message': 'Email ou senha inválidos'}), 401

# O decorator @app.route define que esta função será chamada quando uma requisição GET for feita para /api/users.
@app.route('/api/users', methods=['GET'])
def get_users():
    return jsonify(users_db)


if __name__ == '__main__':
    app.run(debug=True, port=5000)