// Variables
const token = localStorage.getItem("token");
const nombre = localStorage.getItem("usuario_nombre");
const email = localStorage.getItem("usuario_email");
//const bio = localStorage.getItem("usuario_bio");

//Seguridad para que solo ingrese con token
if (!token) {
  location.href = "login.html";
}


// Saludo con nombre
const saludo = document.getElementById("saludo");
saludo.textContent = "Hola, " + nombre;

// Editar  informacion
const valorNombre = document.getElementById("valor-nombre");
const valorEmail = document.getElementById("valor-email");
const verNombre = document.getElementById("ver-nombre");
const formPerfil = document.getElementById("form-perfil");
const inputNombre = document.getElementById("nombre");
const errorPerfil = document.getElementById("error-perfil");

valorNombre.textContent = nombre;
valorEmail.textContent = email;

// Lápiz: pasar a modo edición
document.getElementById("btn-editar").addEventListener("click", function () {
  inputNombre.value = valorNombre.textContent;  // arranca con el nombre actual
  verNombre.hidden = true;
  formPerfil.hidden = false;
  inputNombre.focus();                          // pone el cursor en el campo
});

// Cancelar: volver al modo lectura sin guardar
document.getElementById("btn-cancelar").addEventListener("click", function () {
  formPerfil.hidden = true;
  verNombre.hidden = false;
  errorPerfil.textContent = "";
});

// Guardar: mandar el nombre nuevo a la API
formPerfil.addEventListener("submit", async function (evento) {
  evento.preventDefault();
  errorPerfil.textContent = "";

  const nuevoNombre = inputNombre.value.trim();

  // Validaciones (las mismas que en el registro)
  if (nuevoNombre === "") {
    errorPerfil.textContent = "Ingresá tu nombre";
    return;
  }
  if (nuevoNombre.length < 2) {
    errorPerfil.textContent = "El nombre debe tener al menos 2 caracteres";
    return;
  }

  const usuarioId = localStorage.getItem("usuario_id");

  try {
    const respuesta = await fetch("http://localhost:5000/usuarios/" + usuarioId, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + token     // ← la ruta es privada
      },
      body: JSON.stringify({ nombre: nuevoNombre })
    });

    const datos = await respuesta.json();

    if (!respuesta.ok) {
      errorPerfil.textContent = datos.error;
      return;
    }

    // Todo bien: actualizar los 3 lugares
    valorNombre.textContent = nuevoNombre;
    saludo.textContent = "Hola, " + nuevoNombre;
    localStorage.setItem("usuario_nombre", nuevoNombre);

    // Volver al modo lectura
    formPerfil.hidden = true;
    verNombre.hidden = false;

  } catch (e) {
    errorPerfil.textContent = "No se pudo conectar con el servidor";
  }
});

// Salir
const btnSalir = document.getElementById("btn-salir");

btnSalir.addEventListener("click",function(){
    localStorage.removeItem("token");
    localStorage.removeItem("usuario_id");
    localStorage.removeItem("usuario_nombre");
    localStorage.removeItem("usuario_email");
    location.href = "index.html";
})




// ================ Habilidades =======================================


const selectTipo = document.getElementById("tipo-habilidad");
const selectItem = document.getElementById("item-habilidad");
const selectNivel = document.getElementById("nivel-habilidad");
const formHabilidad = document.getElementById("form-habilidad");
const errorHabilidad = document.getElementById("error-habilidad");
const listaHabilidades = document.getElementById("lista-habilidades");

//Carga el catálogo al entrar
if (selectTipo) {
    selectTipo.addEventListener("change", () => {
        const tipoElegido = selectTipo.value; // va a ser "lenguaje" o "tecnologia"
        
        //selector en estado de carga
        selectItem.innerHTML = '<option value="" disabled selected>Cargando...</option>';
        selectItem.disabled = true;

        //elegimos el endpoint del profe
        const peticion = (tipoElegido === "lenguaje") ? getLenguajes() : getTecnologias();

        peticion
            .then(datos => {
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
                console.error("Falló la API del profe:", error);
                if (errorHabilidad) errorHabilidad.textContent = "Error al cargar el catálogo de Carlos.";
            });
    });
}

//Guarda una habilidad nueva
if (formHabilidad) {
    formHabilidad.addEventListener("submit", function (evento) {
        evento.preventDefault();
        
        const nuevaHabilidad = {
            tipo: selectTipo.value,
            id_item_catalogo: Number(selectItem.value),
            nivel: selectNivel.value
        };

        postHabilidad(nuevaHabilidad)
            .then(() => {
                formHabilidad.reset();
                if (errorHabilidad) errorHabilidad.textContent = "";
                console.log("Habilidad guardada correctamente.");            
                cargarMisHabilidades();
             })
            .catch(error => {
                if (errorHabilidad) errorHabilidad.textContent = "Error al guardar: " + error.message;
            });
    });
}

//Render de la lista de haiblidades con los botones
//...................................................
function cargarMisHabilidades() {
    if (!listaHabilidades) return;

    listaHabilidades.innerHTML = "<p>Cargando habilidades...</p>";

    getMisHabilidades()
        .then(habilidades => {
            listaHabilidades.innerHTML = "";

            if (habilidades.length === 0) {
                listaHabilidades.innerHTML = "<p>Todavía no agregaste ninguna habilidad.</p>";
                return;
            }

            // Recorremos cada habilidad que devolvió el backend
            habilidades.forEach(hab => {
                // Creamos el contenedor del renglón
                const divFila = document.createElement("div");
                divFila.className = "dato__fila";
                divFila.style.marginBottom = "15px";

            
                const spanNombre = document.createElement("span");
                spanNombre.className = "dato__valor";
                spanNombre.textContent = `${hab.item_nombre} (${hab.tipo})`;

                
                const selectNivelEdit = document.createElement("select");
                selectNivelEdit.innerHTML = `
                    <option value="basico" ${hab.nivel === 'basico' ? 'selected' : ''}>Básico</option>
                    <option value="intermedio" ${hab.nivel === 'intermedio' ? 'selected' : ''}>Intermedio</option>
                    <option value="avanzado" ${hab.nivel === 'avanzado' ? 'selected' : ''}>Avanzado</option>
                `;

                //Botón para actualizar el nivel (llama al PUT)
                const btnNivel = document.createElement("button");
                btnNivel.className = "btn btn--secundario";
                btnNivel.textContent = "Cambiar nivel";
                btnNivel.addEventListener("click", () => {
                    const nuevoNivel = selectNivelEdit.value;

                    // Le mandamos el objeto que espera el validador del backend
                    const datosActualizacion = {
                        tipo: hab.tipo,
                        id_item_catalogo: hab.id_item_catalogo,
                        nivel: nuevoNivel
                    };

                    putHabilidad(datosActualizacion)
                        .then(() => {
                            console.log("Nivel actualizado con éxito");
                            cargarMisHabilidades(); //Recargamos par actualizar
                        })
                        .catch(error => alert("Error al actualizar: " + error.message));
                });

                //botón para eliminar (llama al DELETE)
                const btnEliminar = document.createElement("button");
                btnEliminar.className = "btn-icono"; // Podrías ponerle un SVG de tacho de basura
                btnEliminar.textContent = "Eliminar";
                btnEliminar.style.marginLeft = "10px";

                btnEliminar.innerHTML = `
                    <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true">
                        <path d="M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z"/>
                    </svg>
                `;

                btnEliminar.addEventListener("click", () => {
                    if (confirm("¿Seguro que querés borrar esta habilidad?")) {
                        deleteHabilidad(hab.tipo, hab.id_item_catalogo)
                            .then(() => {
                                cargarMisHabilidades(); 
                            })
                            .catch(error => alert("Error al eliminar: " + error.message));
                    }
                });

                divFila.appendChild(spanNombre);
                divFila.appendChild(selectNivelEdit);
                divFila.appendChild(btnNivel);
                divFila.appendChild(btnEliminar);
                
                listaHabilidades.appendChild(divFila);
            });
        })
        .catch(error => {
            listaHabilidades.innerHTML = `<p class="form__error">Error al traer tus datos: ${error.message}</p>`;
        });
}

cargarMisHabilidades();