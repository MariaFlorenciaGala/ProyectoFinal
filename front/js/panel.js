// Variables
const token = localStorage.getItem("token");
const nombre = localStorage.getItem("usuario_nombre");
const email = localStorage.getItem("usuario_email");
const bio = localStorage.getItem("usuario_bio");
const usuarioId = localStorage.getItem("usuario_id");

// Seguridad para que solo ingrese con token
if (!token) {
  location.href = "login.html";
}

// Saludo con nombre
const saludo = document.getElementById("saludo");
saludo.textContent = "Hola, " + nombre;

// Editar informacion
const valorNombre = document.getElementById("valor-nombre");
const valorEmail = document.getElementById("valor-email");
const valorBio = document.getElementById("valor-bio");

valorNombre.textContent = nombre;
valorEmail.textContent = email;
valorBio.textContent = (bio && bio !== "null" && bio !== "undefined") ? bio : "Aún no escribiste tu biografía.";

// edición de nombre
const verNombre = document.getElementById("ver-nombre");
const formPerfil = document.getElementById("form-perfil");
const inputNombre = document.getElementById("nombre");
const errorPerfil = document.getElementById("error-perfil");

// Lápiz: pasar a modo edición
document.getElementById("btn-editar").addEventListener("click", function () {
  inputNombre.value = valorNombre.textContent;
  verNombre.hidden = true;
  formPerfil.hidden = false;
  inputNombre.focus();
});

// Cancelar: volver al modo lectura sin guardar
document.getElementById("btn-cancelar").addEventListener("click", function () {
  formPerfil.hidden = true;
  verNombre.hidden = false;
  errorPerfil.textContent = "";
});

// Guardar: mandar el nombre nuevo a la API
formPerfil.addEventListener("submit", function (evento) {
  evento.preventDefault();
  errorPerfil.textContent = "";

  const nuevoNombre = inputNombre.value.trim();

  if (nuevoNombre === "") {
    errorPerfil.textContent = "Ingresá tu nombre";
    return;
  }
  if (nuevoNombre.length < 2) {
    errorPerfil.textContent = "El nombre debe tener al menos 2 caracteres";
    return;
  }

  putUsuario(usuarioId, { nombre: nuevoNombre })
    .then(() => {
      actualizarEstadoConexion(true); 
      valorNombre.textContent = nuevoNombre;
      saludo.textContent = "Hola, " + nuevoNombre;
      localStorage.setItem("usuario_nombre", nuevoNombre);

      formPerfil.hidden = true;
      verNombre.hidden = false;
    })
    .catch(e => {
      actualizarEstadoConexion(e.status !== undefined);
      if (e instanceof TypeError && e.status === undefined) {
        errorPerfil.textContent = "No se pudo conectar con el servidor";
      } else {
        errorPerfil.textContent = e.message;
      }
    });
});

// edición de bio
const verBio = document.getElementById("ver-bio");
const formBio = document.getElementById("form-bio");
const inputBio = document.getElementById("bio");
const errorBio = document.getElementById("error-bio");

// Lápiz: pasar a modo edición
document.getElementById("btn-editar-bio").addEventListener("click", function () {
  inputBio.value = (bio && bio !== "null" && bio !== "undefined") ? bio : "";
  verBio.hidden = true;
  formBio.hidden = false;
  inputBio.focus();
});

// Cancelar: volver al modo lectura sin guardar
document.getElementById("btn-cancelar-bio").addEventListener("click", function () {
  formBio.hidden = true;
  verBio.hidden = false;
  errorBio.textContent = "";
});

// Guardar: mandar la bio nueva a la API
formBio.addEventListener("submit", function (evento) {
  evento.preventDefault();
  errorBio.textContent = "";

  const nuevaBio = inputBio.value.trim();

  putUsuario(usuarioId, { bio: nuevaBio })
    .then(() => {
      actualizarEstadoConexion(true); 
      valorBio.textContent = nuevaBio || "Aún no escribiste tu biografía.";
      localStorage.setItem("usuario_bio", nuevaBio);
      formBio.hidden = true;
      verBio.hidden = false;
    })
    .catch(e => {
      actualizarEstadoConexion(e.status !== undefined);
      if (e instanceof TypeError && e.status === undefined) {
        errorBio.textContent = "No se pudo conectar con el servidor";
      } else {
        errorBio.textContent = e.message;
      }
    });
});

// Salir
const btnSalir = document.getElementById("btn-salir");
btnSalir.addEventListener("click", function() {
    localStorage.clear();
    location.href = "index.html";
});

// ================ Cambio de contraseña ===============================
const verPassword = document.getElementById("ver-password");
const formPassword = document.getElementById("form-password");
const inputActual = document.getElementById("password-actual");
const inputNueva = document.getElementById("password-nueva");
const inputRepetir = document.getElementById("password-repetir");
const errorPassword = document.getElementById("error-password");
const exitoPassword = document.getElementById("exito-password");

// Lápiz: abre el formulario vacío
document.getElementById("btn-cambiar-password").addEventListener("click", function () {
  formPassword.reset();
  errorPassword.textContent = "";
  exitoPassword.textContent = "";
  verPassword.hidden = true;
  formPassword.hidden = false;
  inputActual.focus();
});

// Cancelar: cierra sin guardar
document.getElementById("btn-cancelar-password").addEventListener("click", function () {
  formPassword.hidden = true;
  verPassword.hidden = false;
  errorPassword.textContent = "";
});

// Guardar
formPassword.addEventListener("submit", function (evento) {
  evento.preventDefault();
  errorPassword.textContent = "";
  exitoPassword.textContent = "";

  const actual = inputActual.value;
  const nueva = inputNueva.value;
  const repetir = inputRepetir.value;

  if (actual === "" || nueva === "" || repetir === "") {
    errorPassword.textContent = "Completá los tres campos";
    return;
  }
  if (nueva.length < 8) {
    errorPassword.textContent = "La contraseña nueva debe tener al menos 8 caracteres";
    return;
  }
  if (nueva !== repetir) {
    errorPassword.textContent = "Las contraseñas nuevas no coinciden";
    return;
  }
  if (nueva === actual) {
    errorPassword.textContent = "La contraseña nueva tiene que ser distinta de la actual";
    return;
  }

  putPassword({ password_actual: actual, password_nueva: nueva })
    .then(() => {
      actualizarEstadoConexion(true);
      formPassword.reset();
      formPassword.hidden = true;
      verPassword.hidden = false;
      exitoPassword.textContent = "¡Listo! Tu contraseña se actualizó.";
    })
    .catch(e => {
      actualizarEstadoConexion(e.status !== undefined); 
      if (e instanceof TypeError && e.status === undefined) {
        errorPassword.textContent = "No se pudo conectar con el servidor";
      } else if (e.status === 403) {
        errorPassword.textContent = "La contraseña actual no es correcta";
      } else {
        errorPassword.textContent = e.message;
      }
    });
});

// ================ Habilidades =======================================
const selectTipo = document.getElementById("tipo-habilidad");
const selectItem = document.getElementById("item-habilidad");
const selectNivel = document.getElementById("nivel-habilidad");
const formHabilidad = document.getElementById("form-habilidad");
const errorHabilidad = document.getElementById("error-habilidad");
const listaHabilidades = document.getElementById("lista-habilidades");
const contenedorAccionesHabilidades = document.getElementById("acciones-habilidades");
const btnGuardarHabilidades = document.getElementById("btn-guardar-habilidades");
const exitoHabilidades = document.getElementById("exito-habilidades");
const errorHabilidadesGeneral = document.getElementById("error-habilidades-general");

let misHabilidadesOriginales = [];

// Limpia los mensajes en pantalla
function limpiarMensajesHabilidades() {
    if (errorHabilidad) errorHabilidad.textContent = "";
    if (exitoHabilidades) exitoHabilidades.textContent = "";
    if (errorHabilidadesGeneral) errorHabilidadesGeneral.textContent = "";
}

// Carga el catálogo al entrar
if (selectTipo) {
    selectTipo.addEventListener("change", () => {
        const tipoElegido = selectTipo.value;
        
        selectItem.innerHTML = '<option value="" disabled selected>Cargando...</option>';
        selectItem.disabled = true;

        const peticion = (tipoElegido === "lenguaje") ? getLenguajes() : getTecnologias();

        peticion
            .then(datos => {
                actualizarEstadoConexion(true);
                selectItem.innerHTML = '<option value="" disabled selected>Elegí un ítem...</option>';
                selectItem.disabled = false;
                
                datos.forEach(item => {
                    const op = document.createElement("option");
                    op.value = item.id;
                    op.textContent = item.nombre;
                    selectItem.appendChild(op);
                });
            })
            .catch(error => {
                actualizarEstadoConexion(error.status !== undefined);
                console.error("Falló la API del catálogo:", error);
                if (errorHabilidad) errorHabilidad.textContent = "Error al cargar el catálogo.";
            });
    });
}

// Guarda una habilidad nueva (+ Añadir)
if (formHabilidad) {
    formHabilidad.addEventListener("submit", function (evento) {
        evento.preventDefault();
        limpiarMensajesHabilidades();
        
        const tipo = selectTipo.value;
        const idItem = selectItem.value;
        const nivel = selectNivel.value;

        // Validación frontend antes de mandar la petición
        if (!tipo || !idItem || !nivel) {
            if (errorHabilidad) {
                errorHabilidad.textContent = "Completá todos los campos: Tipo, Ítem y Nivel.";
            }
            return;
        }
                // Validación frontend antes de mandar la petición
        if (!tipo || !idItem || !nivel) {
            if (errorHabilidad) {
                errorHabilidad.textContent = "Completá todos los campos: Tipo, Ítem y Nivel.";
            }
            return;
        }

        // Si ya tiene esa habilidad, no la mandamos
        const yaExiste = misHabilidadesOriginales.some(
            h => h.tipo === tipo && Number(h.id_item_catalogo) === Number(idItem)
        );

        if (yaExiste) {
            if (errorHabilidad) {
                errorHabilidad.textContent = "Ya tenés esa habilidad. Podés cambiarle el nivel desde la lista.";
            }
            return;
        }

        const nuevaHabilidad = {
            tipo: tipo,
            id_item_catalogo: Number(idItem),
            nivel: nivel
        };

        postHabilidad(nuevaHabilidad)
            .then(() => {
                actualizarEstadoConexion(true);
                formHabilidad.reset();
                selectItem.disabled = true;
                selectItem.innerHTML = '<option value="" disabled selected>Elegí un ítem...</option>';
                selectTipo.value = "";
                selectNivel.value = "";
                cargarMisHabilidades();
             })
            .catch(error => {
                actualizarEstadoConexion(error.status !== undefined);
                if (errorHabilidad) errorHabilidad.textContent = "Error al guardar: " + error.message;
            });
    });
}

// Render de la lista de habilidades
function cargarMisHabilidades() {
    if (!listaHabilidades) return;

    listaHabilidades.innerHTML = "<p>Cargando habilidades...</p>";
    if (contenedorAccionesHabilidades) contenedorAccionesHabilidades.hidden = true;

    getMisHabilidades()
        .then(habilidades => {
            actualizarEstadoConexion(true);
            listaHabilidades.innerHTML = "";
            misHabilidadesOriginales = habilidades || [];

            if (misHabilidadesOriginales.length === 0) {
                listaHabilidades.innerHTML = "<p>Todavía no agregaste ninguna habilidad.</p>";
                if (contenedorAccionesHabilidades) contenedorAccionesHabilidades.hidden = true;
                return;
            }

            if (contenedorAccionesHabilidades) contenedorAccionesHabilidades.hidden = false;

            misHabilidadesOriginales.forEach(hab => {
                const divFila = document.createElement("div");
                divFila.className = "dato__fila";
                divFila.style.marginBottom = "15px";

                const spanNombre = document.createElement("span");
                spanNombre.className = "dato__valor";
                spanNombre.textContent = `${hab.item_nombre} (${hab.tipo})`;

                const selectNivelEdit = document.createElement("select");
                selectNivelEdit.className = "select-nivel-habilidad";
                selectNivelEdit.dataset.tipo = hab.tipo;
                selectNivelEdit.dataset.id = hab.id_item_catalogo;
                selectNivelEdit.innerHTML = `
                    <option value="basico" ${hab.nivel === 'basico' ? 'selected' : ''}>Básico</option>
                    <option value="intermedio" ${hab.nivel === 'intermedio' ? 'selected' : ''}>Intermedio</option>
                    <option value="avanzado" ${hab.nivel === 'avanzado' ? 'selected' : ''}>Avanzado</option>
                `;

                const btnEliminar = document.createElement("button");
                btnEliminar.className = "btn-icono"; 
                btnEliminar.textContent = "Eliminar";
                btnEliminar.style.marginLeft = "10px";
                btnEliminar.setAttribute("type", "button");

                btnEliminar.innerHTML = `
                    <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true">
                        <path d="M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z"/>
                    </svg>
                `;

                btnEliminar.addEventListener("click", () => {
                    limpiarMensajesHabilidades();
                    if (confirm("¿Seguro que querés borrar esta habilidad?")) {
                        deleteHabilidad(hab.tipo, hab.id_item_catalogo)
                            .then(() => {
                                actualizarEstadoConexion(true);
                                cargarMisHabilidades(); 
                            })
                            .catch(error => {
                                actualizarEstadoConexion(error.status !== undefined);
                                if (errorHabilidadesGeneral) errorHabilidadesGeneral.textContent = "Error al eliminar: " + error.message;
                            });
                    }
                });

                divFila.appendChild(spanNombre);
                divFila.appendChild(selectNivelEdit);
                divFila.appendChild(btnEliminar);
                
                listaHabilidades.appendChild(divFila);
            });
        })
        .catch(error => {
            actualizarEstadoConexion(error.status !== undefined);
            const mensaje = document.createElement("p");
            mensaje.className = "form__error";
            mensaje.textContent = `Error al traer tus datos: ${error.message}`;
            listaHabilidades.replaceChildren(mensaje);
        });
}

// Botón general: Guarda todas las habilidades cuyos niveles hayan cambiado
if (btnGuardarHabilidades) {
    btnGuardarHabilidades.addEventListener("click", () => {
        limpiarMensajesHabilidades();

        const selects = document.querySelectorAll(".select-nivel-habilidad");
        const promesasActualizacion = [];

        selects.forEach(select => {
            const tipo = select.dataset.tipo;
            const idItem = Number(select.dataset.id);
            const nivelNuevo = select.value;

            const original = misHabilidadesOriginales.find(
                h => h.tipo === tipo && Number(h.id_item_catalogo) === idItem
            );

            if (original && original.nivel !== nivelNuevo) {
                promesasActualizacion.push(
                    putHabilidad({
                        tipo: tipo,
                        id_item_catalogo: idItem,
                        nivel: nivelNuevo
                    })
                );
            }
        });

        if (promesasActualizacion.length === 0) {
            if (exitoHabilidades) {
                exitoHabilidades.textContent = "No hay cambios pendientes para guardar.";
            }
            return;
        }

        btnGuardarHabilidades.disabled = true;

        Promise.all(promesasActualizacion)
            .then(() => {
                actualizarEstadoConexion(true);
                if (exitoHabilidades) {
                    exitoHabilidades.textContent = "¡Habilidades actualizadas con éxito!";
                }
                cargarMisHabilidades();
            })
            .catch(error => {
                actualizarEstadoConexion(error.status !== undefined);
                if (errorHabilidadesGeneral) {
                    errorHabilidadesGeneral.textContent = "Error al actualizar habilidades: " + error.message;
                }
            })
            .finally(() => {
                btnGuardarHabilidades.disabled = false;
            });
    });
}

// ============================== GESTIÓN DE PROYECTOS ==============================
const listaProyectos = document.getElementById("lista-proyectos");
const formProyecto = document.getElementById("form-proyecto");
const selectLenguajes = document.getElementById("proyecto-lenguajes");
const selectTecnologias = document.getElementById("proyecto-tecnologias");
const contenedorLinks = document.getElementById("contenedor-links");
const btnAgregarLink = document.getElementById("btn-agregar-link");
const errorProyecto = document.getElementById("error-proyecto");

// Carga inicial de catálogos
document.addEventListener("DOMContentLoaded", () => {
    getLenguajes()
        .then(lenguajes => {
            actualizarEstadoConexion(true);
            selectLenguajes.innerHTML = "";
            lenguajes.forEach(l => {
                selectLenguajes.insertAdjacentHTML('beforeend', `<option value="${l.id}">${l.nombre}</option>`);
            });
        })
        .catch(error => {
            actualizarEstadoConexion(error.status !== undefined);
            console.error("Error al cargar lenguajes:", error);
        });

    getTecnologias()
        .then(tecnologias => {
            actualizarEstadoConexion(true); 
            selectTecnologias.innerHTML = "";
            tecnologias.forEach(t => {
                selectTecnologias.insertAdjacentHTML('beforeend', `<option value="${t.id}">${t.nombre}</option>`);
            });
        })
        .catch(error => {
            actualizarEstadoConexion(error.status !== undefined);
            console.error("Error al cargar tecnologías:", error);
        });
});

// Función para insertar filas de links
function agregarFilaLink(tipoSeleccionado = 'repositorio', urlIngresada = '') {
    const html = `
        <div class="fila-link" style="display: flex; gap: 8px; margin-bottom: 8px;">
            <select class="link-tipo">
                <option value="repositorio">Repositorio</option>
                <option value="demo">Demo</option>
                <option value="documentacion">Documentación</option>
                <option value="video">Video</option>
                <option value="otro">Otro</option>
            </select>
            <input type="url" class="link-url" placeholder="https://..." style="flex-grow: 1;">
            <button type="button" class="btn-eliminar-link btn btn--peligro">X</button>
        </div>
    `;
    contenedorLinks.insertAdjacentHTML('beforeend', html);

    const fila = contenedorLinks.lastElementChild;
    fila.querySelector(".link-tipo").value = tipoSeleccionado;
    fila.querySelector(".link-url").value = urlIngresada;
}

btnAgregarLink.addEventListener("click", () => {
    agregarFilaLink();
});

// Delegación de eventos para eliminar fila de links
contenedorLinks.addEventListener("click", (e) => {
    if (e.target.classList.contains("btn-eliminar-link")) {
        if (document.querySelectorAll(".fila-link").length > 1) {
            e.target.closest(".fila-link").remove();
        }
    }
});

// Mostrar/Ocultar formulario de proyectos
document.getElementById("btn-nuevo-proyecto").addEventListener("click", () => {
    formProyecto.reset();
    document.getElementById("proyecto-id").value = "";
    contenedorLinks.innerHTML = ""; 
    agregarFilaLink();
    formProyecto.hidden = false;
});

document.getElementById("btn-cancelar-proyecto").addEventListener("click", () => {
    formProyecto.hidden = true;
});

// Guardar Proyecto (POST / PUT)
formProyecto.addEventListener("submit", (e) => {
    e.preventDefault();
    errorProyecto.textContent = "";

    const lenguajesIds = Array.from(selectLenguajes.selectedOptions).map(op => Number(op.value));
    const tecnologiasIds = Array.from(selectTecnologias.selectedOptions).map(op => Number(op.value));

    if (lenguajesIds.length === 0 || tecnologiasIds.length === 0) {
        errorProyecto.textContent = "Elegí al menos un lenguaje y una tecnología.";
        return;
    }

    const links = Array.from(document.querySelectorAll(".fila-link"))
        .map(fila => ({
            tipo: fila.querySelector(".link-tipo").value,
            url: fila.querySelector(".link-url").value.trim()
        }))
        .filter(link => link.url !== "");

    const etapaActual = document.getElementById("proyecto-etapa").value;
    const inputLimite = document.getElementById("proyecto-fecha-limite").value;
    const proyectoId = document.getElementById("proyecto-id").value;

    const fechaLimite = (inputLimite === "") ? null : inputLimite;

    const hoy = new Date();
    const hoyLocal = `${hoy.getFullYear()}-${String(hoy.getMonth() + 1).padStart(2, '0')}-${String(hoy.getDate()).padStart(2, '0')}`;

    let fechaCreacion = hoyLocal;
    if (proyectoId) {
        const proy = misProyectosActuales.find(p => p.id === Number(proyectoId));
        if (proy && proy.fecha_creacion) {
            const d = new Date(proy.fecha_creacion);
            fechaCreacion = `${d.getUTCFullYear()}-${String(d.getUTCMonth() + 1).padStart(2, '0')}-${String(d.getUTCDate()).padStart(2, '0')}`;
        }
    }

    const fechaFin = (etapaActual === "finalizado") ? hoyLocal : null;

    if (fechaLimite && fechaLimite < fechaCreacion) {
        errorProyecto.textContent = "La fecha límite no puede ser anterior a la fecha de creación.";
        return;
    }

    if (fechaFin && fechaFin < fechaCreacion) {
        errorProyecto.textContent = "La fecha de finalización no puede ser anterior a la fecha de creación.";
        return;
    }

    const datosProyecto = {
        nombre: document.getElementById("proyecto-nombre").value.trim(),
        descripcion: document.getElementById("proyecto-descripcion").value.trim(),
        etapa: etapaActual,
        fecha_creacion: fechaCreacion,
        fecha_limite: fechaLimite, 
        fecha_fin: fechaFin,
        lenguajes_ids: lenguajesIds,
        tecnologias_ids: tecnologiasIds,
        links: links
    };
    
    const peticion = proyectoId ? putProyecto(proyectoId, datosProyecto) : postProyecto(datosProyecto);

    peticion
        .then(() => {
            actualizarEstadoConexion(true);
            formProyecto.reset();
            formProyecto.hidden = true;
            cargarMisProyectos();
        })
        .catch(error => {
            actualizarEstadoConexion(error.status !== undefined);
            if (error instanceof TypeError && error.status === undefined) {
                errorProyecto.textContent = "No se pudo conectar con el servidor";
            } else {
                errorProyecto.textContent = error.message;
            }
        });
});

let misProyectosActuales = []; 

function cargarMisProyectos() {
    if (!listaProyectos) return;
    listaProyectos.innerHTML = "<p>Cargando proyectos...</p>";

    getPortfolioById(usuarioId)
        .then(usuario => {
            actualizarEstadoConexion(true);
            misProyectosActuales = usuario.proyectos || [];

            if (misProyectosActuales.length === 0) {
                listaProyectos.innerHTML = "<p>Todavía no agregaste ningún proyecto.</p>";
                return;
            }

            listaProyectos.innerHTML = "";

            const formatear = (fecha) => fecha ? new Date(fecha).toLocaleDateString('es-AR', {timeZone: 'UTC'}) : null;

            const nombresEtapas = {
                "planificacion": "Planificación",
                "en_desarrollo": "En Desarrollo",
                "en_pausa": "En Pausa",
                "testing": "Testing",
                "produccion": "Producción",
                "mantenimiento": "Mantenimiento",
                "finalizado": "Finalizado"
            };

            misProyectosActuales.forEach(proy => {
                const fila = document.createElement("div");
                fila.className = "dato__fila";
                fila.style.cssText = "margin-bottom: 15px; flex-wrap: wrap;";

                const info = document.createElement("div");
                info.style.flexGrow = "1";

                const valor = document.createElement("span");
                valor.className = "dato__valor";
                valor.style.display = "block";

                const nombre = document.createElement("strong");
                nombre.textContent = proy.nombre;

                const etapa = document.createElement("span");
                etapa.style.cssText = "font-size: 0.9em; color: #555;";
                etapa.textContent = ` (${nombresEtapas[proy.etapa] || proy.etapa})`;

                valor.append(nombre, etapa);

                let textoFechas = `Creado: ${formatear(proy.fecha_creacion)}`;
                if (proy.fecha_actualizacion) textoFechas += ` | Actualizado: ${formatear(proy.fecha_actualizacion)}`;
                if (proy.fecha_limite) textoFechas += ` | Entrega: ${formatear(proy.fecha_limite)}`;
                if (proy.fecha_fin) textoFechas += ` | Finalizado: ${formatear(proy.fecha_fin)}`;

                const fechas = document.createElement("small");
                fechas.style.cssText = "display: block; color: #666; margin-top: 4px;";
                fechas.textContent = textoFechas;

                info.append(valor, fechas);

                const acciones = document.createElement("div");

                const btnEditar = document.createElement("button");
                btnEditar.type = "button";
                btnEditar.className = "btn btn--secundario";
                btnEditar.textContent = "Editar";
                btnEditar.addEventListener("click", () => editarProyecto(proy.id));

                const btnBorrar = document.createElement("button");
                btnBorrar.type = "button";
                btnBorrar.className = "btn-icono";
                btnBorrar.style.marginLeft = "10px";
                btnBorrar.setAttribute("aria-label", "Borrar proyecto");
                btnBorrar.innerHTML = `
                    <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor">
                        <path d="M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z"/>
                    </svg>`;
                btnBorrar.addEventListener("click", () => borrarProyecto(proy.id));

                acciones.append(btnEditar, btnBorrar);

                fila.append(info, acciones);
                listaProyectos.appendChild(fila);
            });
        })
        .catch(error => {
            actualizarEstadoConexion(error.status !== undefined);
            const mensaje = document.createElement("p");
            mensaje.className = "form__error";
            mensaje.textContent = `Error al cargar proyectos: ${error.message}`;
            listaProyectos.replaceChildren(mensaje);
        });
}

function borrarProyecto(id) {
    if (confirm("¿Seguro que querés borrar este proyecto?")) {
        deleteProyecto(id)
            .then(() => {
                actualizarEstadoConexion(true);
                cargarMisProyectos();
            })
            .catch(error => {
                actualizarEstadoConexion(error.status !== undefined);
                const errProy = document.getElementById("error-proyecto");
                if (errProy) errProy.textContent = "Error al eliminar proyecto: " + error.message;
            });     
    }
}

function marcarOpcionesSeleccionadas(select, nombres) {
    Array.from(select.options).forEach(op => {
        op.selected = nombres.includes(op.text);
    });
}

function editarProyecto(id) {
    const proy = misProyectosActuales.find(p => p.id === id);
    if (!proy) return;

    document.getElementById("proyecto-id").value = proy.id;
    document.getElementById("proyecto-nombre").value = proy.nombre;
    document.getElementById("proyecto-descripcion").value = proy.descripcion;
    document.getElementById("proyecto-etapa").value = proy.etapa;
    
    if (proy.fecha_limite) {
        const d = new Date(proy.fecha_limite);
        const fechaFormateada = `${d.getUTCFullYear()}-${String(d.getUTCMonth() + 1).padStart(2, '0')}-${String(d.getUTCDate()).padStart(2, '0')}`;
        document.getElementById("proyecto-fecha-limite").value = fechaFormateada;
    } else {
        document.getElementById("proyecto-fecha-limite").value = "";
    }
    marcarOpcionesSeleccionadas(selectLenguajes, proy.lenguajes || []);
    marcarOpcionesSeleccionadas(selectTecnologias, proy.tecnologias || []);

    contenedorLinks.innerHTML = "";
    if (proy.links && proy.links.length > 0) {
        proy.links.forEach(link => agregarFilaLink(link.tipo, link.url));
    } else {
        agregarFilaLink();
    }

    formProyecto.hidden = false;
    formProyecto.scrollIntoView({ behavior: "smooth" });
}

// ====================================== ELIMINAR CUENTA =========================================
const btnEliminarCuenta = document.getElementById("btn-eliminar-cuenta");
const errorEliminarCuenta = document.getElementById("error-eliminar-cuenta");

if (btnEliminarCuenta) {
    btnEliminarCuenta.addEventListener("click", () => {
        errorEliminarCuenta.textContent = "";

        const confirmado = confirm("¿Estás seguro que querés eliminar tu cuenta? Esta acción no se puede deshacer.");

        if (!confirmado) return;

        const id = localStorage.getItem("usuario_id");

        deleteUsuario(id)
            .then(() => {
                actualizarEstadoConexion(true);
                localStorage.clear();
                location.href = "index.html";
            })
            .catch(error => {
                actualizarEstadoConexion(error.status !== undefined);
                if (error instanceof TypeError && error.status === undefined) {
                    errorEliminarCuenta.textContent = "No se pudo conectar con el servidor";
                } else {
                    errorEliminarCuenta.textContent = error.message || "No se pudo eliminar la cuenta";
                }
            });
    });
}

// Ejecución directa de carga al abrir el panel
cargarMisHabilidades();
cargarMisProyectos();