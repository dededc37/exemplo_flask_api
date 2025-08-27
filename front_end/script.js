function mostrar(id) {
    const loginDiv = document.getElementById('login');
    const cadastroDiv = document.getElementById('cadastro');

    // Limpa mensagens
    document.getElementById('login-message').textContent = '';
    document.getElementById('register-message').textContent = '';

    const alvo = document.getElementById(id); // pega a div alvo pelo id

    [loginDiv, cadastroDiv].forEach(div => {
        if (div === alvo) {
            div.classList.add('ativo');
            div.classList.remove('inativo');
        } else {
            div.classList.add('inativo');
            div.classList.remove('ativo');
        }
    });
}

// A função agora recebe 'event'
async function login(event) {
    // 1. Previne o comportamento padrão do formulário (recarregar a página)
    event.preventDefault();

    const email = document.getElementById('email-login').value;
    const password = document.getElementById('password-login').value;
    const messageElement = document.getElementById('login-message');

    const data = {
        email: email,
        password: password
    };

    try {
        const resposta = await fetch('http://127.0.0.1:5000/api/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const resultado = await resposta.json(); // Converte a resposta da API para JSON

        // 2. Verifica se a requisição foi bem-sucedida (status 2xx)
        if (resposta.ok) {
            messageElement.textContent = resultado.message;
            messageElement.className = 'message success'; // Aplica a classe de sucesso (verde)

            // 3. Armazena o token no localStorage
            localStorage.setItem('authToken', resultado.token);
            
            console.log('Login bem-sucedido! Token salvo:', resultado.token);
            // Opcional: Redirecionar o usuário após o login
            // window.location.href = '/dashboard.html';
        } else {
            // Se deu erro (status 4xx ou 5xx)
            messageElement.textContent = resultado.message;
            messageElement.className = 'message error'; // Aplica a classe de erro (vermelho)
        }

    } catch (error) {
        // Erro de rede ou conexão
        messageElement.textContent = 'Erro de conexão com o servidor.';
        messageElement.className = 'message error';
        console.error('Erro ao fazer login:', error);
    }
}

// A função agora recebe 'event'
async function registrar(event) {
    // 1. Previne o comportamento padrão do formulário
    event.preventDefault();

    const name = document.getElementById('name-register').value;
    const email = document.getElementById('email-register').value;
    const password = document.getElementById('password-register').value;
    const messageElement = document.getElementById('register-message');
    
    const data = {
        name: name,
        email: email,
        password: password
    };

    try {
        const resposta = await fetch('http://127.0.0.1:5000/api/registrar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const resultado = await resposta.json();

        if (resposta.ok) {
            messageElement.textContent = resultado.message;
            messageElement.className = 'message success';
            // Opcional: Limpar o formulário após o sucesso
            // document.getElementById('cadastro').querySelector('form').reset();
        } else {
            messageElement.textContent = resultado.message;
            messageElement.className = 'message error';
        }
    } catch (error) {
        messageElement.textContent = 'Erro de conexão com o servidor.';
        messageElement.className = 'message error';
        console.error('Erro ao registrar:', error);
    }
}