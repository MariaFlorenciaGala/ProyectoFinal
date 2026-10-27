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