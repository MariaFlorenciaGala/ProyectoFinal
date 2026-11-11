document.addEventListener("DOMContentLoaded", () => {
    const contenedor = document.querySelector("#lista");

    getPortfolio()
        .then(devs => {
            actualizarEstadoConexion(true);
            mostrarDesarrolladores(devs);
        })
        .catch(error => {
            actualizarEstadoConexion(error.status !== undefined);
            console.error("Error al cargar la lista de desarrolladores:", error);
            contenedor.innerHTML = '<p class="listado__mensaje">No se pudieron cargar los portfolios en este momento.</p>';
        });
});

// Arma una tarjeta por desarrollador
function mostrarDesarrolladores(lista) {
    const contenedor = document.querySelector("#lista");
    contenedor.innerHTML = "";

    if (lista.length === 0) {
        contenedor.innerHTML = '<p class="listado__mensaje">Todavía no hay desarrolladores registrados.</p>';
        return;
    }

    for (const d of lista) {
        const a = document.createElement("a");
        a.className = "dev";
        a.href = `perfil.html?id=${d.id}`;

        const avatar = document.createElement("span");
        avatar.className = "dev__avatar";
        avatar.textContent = obtenerIniciales(d.nombre);

        const nombre = document.createElement("h3");
        nombre.className = "dev__nombre";
        nombre.textContent = d.nombre;

        const ver = document.createElement("span");
        ver.className = "dev__ver";
        ver.textContent = "Ver portfolio →";

        a.append(avatar, nombre, ver);
        contenedor.appendChild(a);
    }
}

// "Ana" -> "A", "Ana Pérez" -> "AP"
function obtenerIniciales(nombre) {
    return nombre.trim().split(" ").slice(0, 2).map(p => p[0].toUpperCase()).join("");
}

// menú superior según la sesión
const token = localStorage.getItem("token");
const menuLinks = document.querySelector(".menu__links");

if (token) {
    // si hay token cambian los botones
    menuLinks.innerHTML = `
        <a href="panel.html" class="btn btn--secundario" ;">Mi Panel</a>
        <button id="btn-salir-index" class="btn">Cerrar Sesión</button>
    `;
    // cerrar sesión
    document.getElementById("btn-salir-index").addEventListener("click", () => {
        localStorage.clear();
        location.reload();
    });

    // cambia la redirección del botón de la portada si el usuario inició sesión
    const btnPortada = document.querySelector("#btn-portada");
    if (btnPortada) {
        btnPortada.href = "panel.html";
        btnPortada.textContent = "Ir a mi panel";
    }
}