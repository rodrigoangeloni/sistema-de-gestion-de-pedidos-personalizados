document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('login-form');
    const authMessage = document.getElementById('auth-message');
    const adminPanel = document.getElementById('admin-panel');
    const userEmailSpan = document.getElementById('user-email');
    const logoutButton = document.getElementById('logout-button');

    const createClientForm = document.getElementById('create-client-form');
    const clientList = document.getElementById('client-list');

    const createProductForm = document.getElementById('create-product-form');
    const productList = document.getElementById('product-list');

    const createPedidoForm = document.getElementById('create-pedido-form');
    const pedidoList = document.getElementById('pedido-list');

    let token = localStorage.getItem('token');

    const showAdminPanel = (email) => {
        document.getElementById('auth-section').style.display = 'none';
        adminPanel.style.display = 'block';
        userEmailSpan.textContent = email;
        fetchClients();
        fetchProducts();
        fetchPedidos();
    };

    const showLoginForm = () => {
        document.getElementById('auth-section').style.display = 'block';
        adminPanel.style.display = 'none';
        authMessage.textContent = '';
        localStorage.removeItem('token');
        token = null;
    };

    // Autenticación
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const email = e.target.email.value;
        const password = e.target.password.value;

        const formData = new URLSearchParams();
        formData.append('username', email);
        formData.append('password', password);

        try {
            const response = await fetch('/api/v1/auth/token', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: formData.toString(),
            });

            if (response.ok) {
                const data = await response.json();
                token = data.access_token;
                localStorage.setItem('token', token);
                showAdminPanel(email);
            } else {
                const errorData = await response.json();
                authMessage.textContent = errorData.detail || 'Error de autenticación';
            }
        } catch (error) {
            authMessage.textContent = 'Error de red o servidor';
            console.error('Error:', error);
        }
    });

    logoutButton.addEventListener('click', () => {
        showLoginForm();
    });

    // CRUD Clientes
    const fetchClients = async () => {
        try {
            const response = await fetch('/api/v1/clientes/', {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });
            if (response.ok) {
                const clients = await response.json();
                clientList.innerHTML = '';
                clients.forEach(client => {
                    const li = document.createElement('li');
                    li.textContent = `${client.nombre} (${client.ci}) - ${client.email || 'N/A'}`;
                    clientList.appendChild(li);
                });
            } else {
                console.error('Error al obtener clientes:', await response.json());
            }
        } catch (error) {
            console.error('Error de red al obtener clientes:', error);
        }
    };

    createClientForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const newClient = {
            ci: e.target['client-ci'].value,
            nombre: e.target['client-nombre'].value,
            email: e.target['client-email'].value,
            telefono: e.target['client-telefono'].value,
            direccion: e.target['client-direccion'].value,
        };

        try {
            const response = await fetch('/api/v1/clientes/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify(newClient),
            });

            if (response.ok) {
                e.target.reset();
                fetchClients();
            } else {
                console.error('Error al crear cliente:', await response.json());
            }
        } catch (error) {
            console.error('Error de red al crear cliente:', error);
        }
    });

    // CRUD Productos
    const fetchProducts = async () => {
        try {
            const response = await fetch('/api/v1/productos/', {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });
            if (response.ok) {
                const products = await response.json();
                productList.innerHTML = '';
                products.forEach(product => {
                    const li = document.createElement('li');
                    li.textContent = `${product.nombre} - $${product.precio} (${product.descripcion || 'N/A'})`;
                    productList.appendChild(li);
                });
            } else {
                console.error('Error al obtener productos:', await response.json());
            }
        } catch (error) {
            console.error('Error de red al obtener productos:', error);
        }
    };

    createProductForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const newProduct = {
            nombre: e.target['product-nombre'].value,
            descripcion: e.target['product-descripcion'].value,
            precio: parseFloat(e.target['product-precio'].value),
        };

        try {
            const response = await fetch('/api/v1/productos/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify(newProduct),
            });

            if (response.ok) {
                e.target.reset();
                fetchProducts();
            } else {
                console.error('Error al crear producto:', await response.json());
            }
        } catch (error) {
            console.error('Error de red al crear producto:', error);
        }
    });

    // CRUD Pedidos
    const fetchPedidos = async () => {
        try {
            const response = await fetch('/api/v1/pedidos/', {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });
            if (response.ok) {
                const pedidos = await response.json();
                pedidoList.innerHTML = '';
                pedidos.forEach(pedido => {
                    const li = document.createElement('li');
                    li.textContent = `Pedido #${pedido.id} - ${pedido.producto} (${pedido.cantidad} unidades) para Cliente ID: ${pedido.cliente_id} - Estado: ${pedido.estado}`;
                    pedidoList.appendChild(li);
                });
            } else {
                console.error('Error al obtener pedidos:', await response.json());
            }
        } catch (error) {
            console.error('Error de red al obtener pedidos:', error);
        }
    };

    createPedidoForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const newPedido = {
            producto: e.target['pedido-producto'].value,
            descripcion: e.target['pedido-descripcion'].value,
            cantidad: parseInt(e.target['pedido-cantidad'].value),
            precio_unitario: parseFloat(e.target['pedido-precio-unitario'].value),
            precio_total: parseFloat(e.target['pedido-precio-total'].value),
            modalidad_pago: e.target['pedido-modalidad-pago'].value,
            cliente_id: parseInt(e.target['pedido-cliente-id'].value),
        };

        try {
            const response = await fetch('/api/v1/pedidos/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify(newPedido),
            });

            if (response.ok) {
                e.target.reset();
                fetchPedidos();
            } else {
                console.error('Error al crear pedido:', await response.json());
            }
        } catch (error) {
            console.error('Error de red al crear pedido:', error);
        }
    });

    // Inicialización
    if (token) {
        // Intentar obtener el email del usuario a partir del token (simplificado)
        // En una app real, se haría una llamada a /users/me o se decodificaría el JWT de forma segura
        const payload = JSON.parse(atob(token.split('.')[1]));
        showAdminPanel(payload.sub);
    } else {
        showLoginForm();
    }
});