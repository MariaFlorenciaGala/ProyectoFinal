const API_URL = "http://127.0.0.1:5000";


// =========================================================
// handleResponse — maneja la respuesta de la API, devolviendo JSON o lanzando un error
// =========================================================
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

// =========================================================
// GET /portfolio — obtener todos los desarrolladores 
// =========================================================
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

// =========================================================
// POST /habilidades — crear una habilidad
// =========================================================
function postHabilidades(habilidad) {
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

// =========================================================
// Función genérica para consumir endpoints GET (index y perfil)
// =========================================================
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