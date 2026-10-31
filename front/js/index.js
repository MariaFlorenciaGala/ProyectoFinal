document.addEventListener("DOMContentLoaded", async () => {
    const contenedor = document.querySelector("#lista");
    
    try {
        const devs = await api("/portfolio");
        
        for (const d of devs) {
            // Se crea el enlace que actua como tarjeta
            const a = document.createElement("a");
            a.className = "tarjeta"; 
            a.style.display = "block"; 
            a.href = `perfil.html?id=${d.id}`; 
            
            const h3 = document.createElement("h3");
            h3.textContent = d.nombre; // Uso de textContent por seguridad
            
            a.appendChild(h3);
            contenedor.appendChild(a);
        }
    } catch (error) {
        console.error("Error al cargar la lista de desarrolladores:", error);
        contenedor.textContent = "No se pudieron cargar los portfolios en este momento.";
    }
});