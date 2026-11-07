const estadoPunto = document.getElementById("estado-punto");
const estadoTexto = document.getElementById("estado-texto");

function actualizarEstadoConexion(ok) {
    estadoPunto.classList.remove("estado__punto--ok", "estado__punto--error");
    if (ok) {
        estadoPunto.classList.add("estado__punto--ok");
        estadoTexto.textContent = "Conectado a la API";
    } else {
        estadoPunto.classList.add("estado__punto--error");
        estadoTexto.textContent = "Sin conexión con la API";
    }
}