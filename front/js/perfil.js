document.addEventListener("DOMContentLoaded", () => {
    const parametros = new URLSearchParams(window.location.search);
    const idUsuario = parametros.get("id");

    if (!idUsuario) {
        document.querySelector("#perfil-nombre").textContent = "Usuario no especificado";
        return;
    }

    getPortfolioById(idUsuario)
        .then(datos => {
            actualizarEstadoConexion(true);
            document.querySelector("#perfil-nombre").textContent = datos.usuario.nombre;
            document.querySelector("#perfil-nombre").nextElementSibling.textContent = datos.usuario.email;
            document.querySelector("#perfil-bio").textContent = datos.usuario.bio || "Este desarrollador aún no ha escrito su biografía.";

            const lenguajes = datos.habilidades.lenguajes.map(l => `${l.nombre} (${l.nivel})`).join(" • ");
            document.querySelector("#perfil-lenguajes").textContent = lenguajes || "No hay lenguajes registrados";

            const tecnologias = datos.habilidades.tecnologias.map(t => `${t.nombre} (${t.nivel})`).join(" • ");
            document.querySelector("#perfil-tecnologias").textContent = tecnologias || "No hay tecnologías registradas";

            const contenedorProyectos = document.querySelector("#perfil-proyectos");
            contenedorProyectos.innerHTML = ""; 

            if (datos.proyectos.length === 0) {
                contenedorProyectos.textContent = "Este usuario aún no subió proyectos.";
                return;
            }

            datos.proyectos.forEach(p => {
                const tarjeta = document.createElement("div");
                tarjeta.className = "tarjeta";

                const titulo = document.createElement("h3");
                titulo.textContent = p.nombre;

                const descripcion = document.createElement("p");
                descripcion.textContent = p.descripcion;
                descripcion.style.textAlign = "left";

                const nombresEtapas = {
                    "planificacion": "Planificación",
                    "en_desarrollo": "En Desarrollo",
                    "en_pausa": "En Pausa",
                    "testing": "Testing",
                    "produccion": "Producción",
                    "mantenimiento": "Mantenimiento",
                    "finalizado": "Finalizado"
                };
                
                const formatear = (fecha) => fecha ? new Date(fecha).toLocaleDateString('es-AR', { timeZone: 'UTC' }) : null;
                
                let textoFechas = `Creado: ${formatear(p.fecha_creacion)}`;
                if (p.fecha_actualizacion) textoFechas += ` | Actualizado: ${formatear(p.fecha_actualizacion)}`;
                if (p.fecha_limite) textoFechas += ` | Entrega: ${formatear(p.fecha_limite)}`;
                if (p.fecha_fin) textoFechas += ` | Finalizado: ${formatear(p.fecha_fin)}`;

                //detalles ahora incluye fechas
                const detalles = document.createElement("div");
                detalles.className = "dato__etiqueta";
                detalles.innerHTML = `Etapa: ${nombresEtapas[p.etapa] || p.etapa} <br>
                                      Lenguajes: ${p.lenguajes ? p.lenguajes.join(", ") : "No especificado"} <br>
                                      Tecnologías: ${p.tecnologias ? p.tecnologias.join(", ") : "No especificado"} <br>
                                      <span style="color: #666; font-size: 0.9em; display: block; margin-top: 8px;">
                                        ${textoFechas}
                                      </span>`;

                tarjeta.appendChild(titulo);
                tarjeta.appendChild(descripcion);
                tarjeta.appendChild(detalles);
                
                if (p.links && p.links.length > 0) {
                    const cajaLinks = document.createElement("div");
                    cajaLinks.style.marginTop = "12px";
                    
                    p.links.forEach(link => {
                        const a = document.createElement("a");
                        a.href = link.url;
                        a.className = "btn btn--secundario";
                        a.style.marginRight = "10px";
                        a.textContent = `Ver ${link.tipo}`;
                        a.target = "_blank";
                        cajaLinks.appendChild(a);
                    });
                    tarjeta.appendChild(cajaLinks);
                }

                contenedorProyectos.appendChild(tarjeta);
            });
        })
        .catch(error => {
            actualizarEstadoConexion(error.status !== undefined);
            console.error("Error al cargar el perfil:", error);
            document.querySelector("#perfil-nombre").textContent = "Error al cargar los datos";
        });
});

// menú superior según la sesión
    const token = localStorage.getItem("token");
    const menuLinks = document.querySelector(".menu__links");

    if (token) {
        // si hay token cambian los botones
        menuLinks.innerHTML = `
            <a href="index.html">Volver al inicio</a>
            <a href="panel.html" class="btn btn--secundario" style="margin-right: 10px;">Mi Panel</a>
            <button id="btn-salir-index" class="btn">Cerrar Sesión</button>
        `;
        // cerrar sesión
        document.getElementById("btn-salir-index").addEventListener("click", () => {
            localStorage.clear();
            location.reload(); 
        });
    }