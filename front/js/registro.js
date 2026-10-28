const form = document.getElementById("form-registro");
const inputNombre = document.getElementById("nombre");
const inputEmail = document.getElementById("email");
const inputPassword = document.getElementById("password");
const error = document.getElementById("error");

const API_URL = "http://localhost:5000";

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

  try {
    // Mandar los datos a la API
    const respuesta = await fetch(API_URL + "/auth/registro", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        nombre: nombre,
        email: email,
        password: password,
      }),
    });

    const datos = await respuesta.json(); // leer el JSON que volvió

    if (!respuesta.ok) {
      // 409 (email repetido) o 400: mostrar el mensaje de la API.
      error.textContent = datos.error;
      return;
    }

    //Todo bien: avisar en verde y llevar al login.
    error.style.color = "var(--exito)";
    error.textContent = "¡Cuenta creada! Ya podés ingresar";
    setTimeout(function () {
      location.href = "login.html";
    }, 1500);
  } catch (e) {
    // El servidor no respondió (apagado o sin conexión)
    error.textContent = "No se pudo conectar con el servidor";
  }
});
