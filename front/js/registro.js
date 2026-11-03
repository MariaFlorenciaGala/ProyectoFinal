const form = document.getElementById("form-registro");
const inputNombre = document.getElementById("nombre");
const inputEmail = document.getElementById("email");
const inputPassword = document.getElementById("password");
const error = document.getElementById("error");

//const API_URL = "http://localhost:5000";

// Patrón simple de email: algo@algo.algo, sin espacios
const PATRON_EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

//Escuchar el envío del formulario
form.addEventListener("submit", async function (evento) {
  evento.preventDefault(); // frena la recarga de la página
  error.style.color = ""; // vuelve al color del CSS (rojo)

  // Leer los valores (trim saca espacios del principio y del final)
  const nombre = inputNombre.value.trim();
  const email = inputEmail.value.trim();
  const password = inputPassword.value;

  // Validar: si algo falla, mostrar el mensaje y cortar con return
  if (nombre === "") {
    error.textContent = "Ingresá tu nombre";
    return;
  }
  if (nombre.length < 2) {
    error.textContent = "El campo Nombre debe tener al menos 2 caracteres";
    return;
  }
  if (email === "") {
    error.textContent = "Ingresá tu email";
    return;
  }

  if (!PATRON_EMAIL.test(email)) {
    error.textContent = "El email es inválido";
    return;
  }

  if (password === "") {
    error.textContent = "Ingresá tu contraseña";
    return;
  }

  if (password.length < 8) {
    error.textContent = "La contraseña debe tener al menos 8 caracteres";
    return;
  }

  error.textContent = "";

  // Delegamos la petición a api.js
  postRegistro({ nombre: nombre, email: email, password: password })
    .then(() => {
      error.style.color = "var(--exito)";
      error.textContent = "¡Cuenta creada! Ya podés ingresar";
      setTimeout(function () {
        location.href = "login.html";
      }, 1500);
    })
    .catch(e => {
      if (e instanceof TypeError && e.status === undefined) {
        error.textContent = "No se pudo conectar con el servidor";
      } else {
        error.textContent = e.message; 
      }
    });
});