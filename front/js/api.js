const API_URL = "http://127.0.0.1:5000"; // URL base del backend Flask
const API_EXTERNA_URL = "https://carlosdevuni.pythonanywhere.com/api/v0"; // URL temporal base de la API del profe (expira 05/11)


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
            const error = new Error(data.message || data.error || `Código HTTP: ${response.status} ${response.statusText}`);
            error.status = response.status;
            error.statusText = response.statusText;
            return Promise.reject(error);
        });
}


// GET /portfolio — obtener todos los desarrolladores 
// ..................................................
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



/*// ================= CATALOGOS EXTERNOS (API del Profes) =======================

function getLenguajes() {
    const requestOptions = { method: 'GET', headers: { 'Accept': 'application/json' } };
    return fetch(API_EXTERNA_URL + '/lenguajes', requestOptions)
        .then(response => handleResponse(response));
}

function getTecnologias() {
    const requestOptions = { method: 'GET', headers: { 'Accept': 'application/json' } };
    return fetch(API_EXTERNA_URL + '/tecnologias', requestOptions)
        .then(response => handleResponse(response));
}


*/

function getLenguajes() {
    const requestOptions = { method: 'GET', headers: { 'Accept': 'application/json' } };
    // Ahora apunta a tu puente Flask local
    return fetch(API_URL + '/lenguajes', requestOptions)
        .then(response => handleResponse(response));
}

function getTecnologias() {
    const requestOptions = { method: 'GET', headers: { 'Accept': 'application/json' } };
    // Ahora apunta a tu puente Flask local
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
// ........................................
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
// ..............................................................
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
// ................................................................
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



// ======================================================================
// Función genérica para consumir endpoints GET (index y perfil)
// .............................................................
function api(endpoint) {
    const requestOptions = {
        method: 'GET',
        headers: {
            'Accept': 'application/json'
        }
    };

    return fetch(API_URL + endpoint, requestOptions)
        .then(response => handleResponse(response));
}

// =========================================================
// POST /auth/login — iniciar sesión
// =========================================================
function postLogin(credenciales) {
    const requestOptions = {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(credenciales)
    };

    return fetch(API_URL + '/auth/login', requestOptions)
        .then(response => handleResponse(response));
}

// =========================================================
// POST /auth/registro — crear nuevo usuario
// =========================================================
function postRegistro(usuario) {
    const requestOptions = {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(usuario)
    };

    return fetch(API_URL + '/auth/registro', requestOptions)
        .then(response => handleResponse(response));
}

// =========================================================
// GET /portfolio/{id} — obtener un perfil específico
// =========================================================
function getPortfolioById(id) {
    const requestOptions = {
        method: 'GET',
        headers: { 'Accept': 'application/json' }
    };
    return fetch(API_URL + '/portfolio/' + id, requestOptions)
        .then(response => handleResponse(response));
}

// =========================================================
// PUT /usuarios/{id} — actualizar datos del usuario
// =========================================================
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