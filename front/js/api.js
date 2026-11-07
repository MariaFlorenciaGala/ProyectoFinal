const API_URL = "http://127.0.0.1:5000"; // URL base del backend Flask



// handleResponse — maneja la respuesta de la API, devolviendo JSON o lanzando un error
// .....................................................................................
function handleResponse(response) {
    if (response.status === 204) {
        return null;
    }

    return response.json()
        .catch(() => {
            throw new Error(`El servidor no devolvió JSON (status ${response.status})`);
        })
        .then(data => {
            if (response.ok) {
                return data;
            }
            // Token vencido o inválido: limpiar la sesión y volver al login
            if (response.status === 401 && localStorage.getItem("token")) {
                localStorage.clear();
                location.href = "login.html";
            }
            const error = new Error(data.message || data.error || `Código HTTP: ${response.status} ${response.statusText}`);
            error.status = response.status;
            error.statusText = response.statusText;
            return Promise.reject(error);
        });
}


//================================= CATALOGO ==============================

function getLenguajes() {
    const requestOptions = { method: 'GET', headers: { 'Accept': 'application/json' } };
    // Ahora apunta a tu puente Flask local
    return fetch(API_URL + '/lenguajes', requestOptions)
        .then(response => handleResponse(response));
}

function getTecnologias() {
    const requestOptions = { method: 'GET', headers: { 'Accept': 'application/json' } };
    // apunta al Flask local
    return fetch(API_URL + '/tecnologias', requestOptions)
        .then(response => handleResponse(response));
}


//================================= HABILIDADES ============================

// GET de las habilidades del usuario actual
function getMisHabilidades() {
    const requestOptions = {
        method: 'GET',
        headers: {
            'Accept': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem("token")}`
        }
    };
    return fetch(API_URL + '/habilidades', requestOptions)
        .then(response => handleResponse(response));
}

// POST /habilidades — crear una habilidad
function postHabilidad(habilidad) {
    const requestOptions = {
        method: 'POST',
        headers: {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            // Agregamos token
            'Authorization': `Bearer ${localStorage.getItem("token")}` 
        },
        body: JSON.stringify(habilidad)
    };

    return fetch(API_URL + '/habilidades', requestOptions)
        .then(response => handleResponse(response));
}


// PUT /habilidades — actualizar el nivel de una habilidad
function putHabilidad(datosHabilidad) {
    const requestOptions = {
        method: 'PUT',
        headers: {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem("token")}`
        },
        body: JSON.stringify(datosHabilidad)
    };
    return fetch(API_URL + '/habilidades', requestOptions)
        .then(response => handleResponse(response));
}


// DELETE /habilidades/{id} — eliminar una habilidad
function deleteHabilidad(tipo, id_item_catalogo) {
    const requestOptions = {
        method: 'DELETE',
        headers: {
            'Accept': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem("token")}`
        }
    };
    return fetch(API_URL + '/habilidades/' + tipo + '/' + id_item_catalogo, requestOptions)
        .then(response => handleResponse(response));
}


// =============================== PORTFOLIO ===================================

// GET /portfolio — obtener todos los desarrolladores 
function getPortfolio() {
    const requestOptions = {
        method: 'GET',
        headers: {
            'Accept': 'application/json'
        }
    };

    return fetch(API_URL + '/portfolio', requestOptions)
        .then(response => handleResponse(response));
}


// GET /portfolio/{id} — obtener un perfil específico
function getPortfolioById(id) {
    const requestOptions = {
        method: 'GET',
        headers: { 'Accept': 'application/json' }
    };
    return fetch(API_URL + '/portfolio/' + id, requestOptions)
        .then(response => handleResponse(response));
}



// =================================== LOGIN ==================================

// POST /auth/login — iniciar sesión
function postLogin(credenciales) {
    const requestOptions = {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(credenciales)
    };

    return fetch(API_URL + '/auth/login', requestOptions)
        .then(response => handleResponse(response));
}



// ============================== CRUD PERFILES ================================

// GET /usuarios/{id} — obtener datos privados del perfil del usuario (requiere el token)
function getUsuario(id) {
    const requestOptions = {
        method: 'GET',
        headers: {
            'Accept': 'application/json',
            'Authorization': 'Bearer ' + localStorage.getItem("token")
        }
    };
    return fetch(API_URL + '/usuarios/' + id, requestOptions)
        .then(response => handleResponse(response));
}

// POST /auth/registro — crear nuevo usuario
function postRegistro(usuario) {
    const requestOptions = {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(usuario)
    };

    return fetch(API_URL + '/auth/registro', requestOptions)
        .then(response => handleResponse(response));
}


// PUT /usuarios/{id} — actualizar datos del usuario
function putUsuario(id, datos) {
    const requestOptions = {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': 'Bearer ' + localStorage.getItem("token")
        },
        body: JSON.stringify(datos)
    };
    return fetch(API_URL + '/usuarios/' + id, requestOptions)
        .then(response => handleResponse(response));
}


// DELETE /usuarios/{id} — eliminar la cuenta del usuario
function deleteUsuario(id) {
    const requestOptions = {
        method: 'DELETE',
        headers: {
            'Accept': 'application/json',
            'Authorization': 'Bearer ' + localStorage.getItem("token")
        }
    };
    return fetch(API_URL + '/usuarios/' + id, requestOptions)
        .then(response => handleResponse(response));
}



// ================================== PROYECTOS ==================================

function postProyecto(datos) {
    const requestOptions = {
        method: 'POST',
        headers: {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'Authorization': 'Bearer ' + localStorage.getItem("token")
        },
        body: JSON.stringify(datos)
    };
    return fetch(API_URL + '/proyectos', requestOptions).then(handleResponse);
}


function putProyecto(id, datos) {
    const requestOptions = {
        method: 'PUT',
        headers: {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'Authorization': 'Bearer ' + localStorage.getItem("token")
        },
        body: JSON.stringify(datos)
    };
    return fetch(API_URL + '/proyectos/' + id, requestOptions).then(handleResponse);
}


function deleteProyecto(id) {
    const requestOptions = {
        method: 'DELETE',
        headers: {
            'Accept': 'application/json',
            'Authorization': 'Bearer ' + localStorage.getItem("token")
        }
    };
    return fetch(API_URL + '/proyectos/' + id, requestOptions).then(handleResponse);
}



// =================================== CONTRASEÑA =========================================

// PUT /auth/password — cambiar la contraseña del usuario logueado
function putPassword(datos) {
    const requestOptions = {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': 'Bearer ' + localStorage.getItem("token")
        },
        body: JSON.stringify(datos)
    };
    return fetch(API_URL + '/auth/password', requestOptions)
        .then(response => handleResponse(response));
}