document.addEventListener("DOMContentLoaded", () => {
    const contenedor = document.querySelector("#lista");
    
    getPortfolio()
        .then(devs => {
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
            console.error("Error al cargar la lista de desarrolladores:", error);
            contenedor.textContent = "No se pudieron cargar los portfolios en este momento.";
        });
});