const form = document.getElementById("form-login");
const inputEmail = document.getElementById("email");
const inputPassword = document.getElementById("password");
const error = document.getElementById("error");

//const API_URL = "http://localhost:5000";

// Patrón simple de email: algo@algo.algo, sin espacios
const PATRON_EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

//Escuchar el envío del formulario
form.addEventListener("submit", function (evento) {
  evento.preventDefault(); // frena la recarga de la página

  // Leer los valores (trim saca espacios del principio y del final)
  const email = inputEmail.value.trim();
  const password = inputPassword.value;

  // Validar: si algo falla, mostrar el mensaje y cortar con return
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
  postLogin({ email: email, password: password })
    .then(datos => {
      localStorage.setItem("token", datos.token);
      localStorage.setItem("usuario_id", datos.usuario.id);
      localStorage.setItem("usuario_nombre", datos.usuario.nombre);
      localStorage.setItem("usuario_email", datos.usuario.email);
      localStorage.setItem("usuario_bio", datos.usuario.bio);
      location.href = "panel.html";
    })
    .catch(e => {
      if (e instanceof TypeError && e.status === undefined) {
        error.textContent = "No se pudo conectar con el servidor";
      } else {
        error.textContent = e.message; 
      }
    });
});
