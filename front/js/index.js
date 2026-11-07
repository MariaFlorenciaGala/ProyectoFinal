document.addEventListener("DOMContentLoaded", () => {
    const contenedor = document.querySelector("#lista");
    
    getPortfolio()
        .then(devs => {
            actualizarEstadoConexion(true);
            for (const d of devs) {
                const a = document.createElement("a");
                a.className = "tarjeta"; 
                a.style.display = "block"; 
                a.href = `perfil.html?id=${d.id}`; 
                
                const h3 = document.createElement("h3");
                h3.textContent = d.nombre; 
                
                a.appendChild(h3);
                contenedor.appendChild(a);
            }
        })
        .catch(error => {
            actualizarEstadoConexion(error.status !== undefined);
            console.error("Error al cargar la lista de desarrolladores:", error);
            contenedor.textContent = "No se pudieron cargar los portfolios en este momento.";
        });
});

// menú superior según la sesión
    const token = localStorage.getItem("token");
    const menuLinks = document.querySelector(".menu__links");

    if (token) {
        // si hay token cambian los botones
        menuLinks.innerHTML = `
            <a href="panel.html" class="btn btn--secundario" style="margin-right: 10px;">Mi Panel</a>
            <button id="btn-salir-index" class="btn">Cerrar Sesión</button>
        `;
        // cerrar sesión
        document.getElementById("btn-salir-index").addEventListener("click", () => {
            localStorage.clear();
            location.reload(); 
        });
    }