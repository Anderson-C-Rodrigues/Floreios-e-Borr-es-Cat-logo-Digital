const formLogin = document.getElementById("loginForm");
const mensagemLogin = document.getElementById("mensagemLogin");

formLogin.addEventListener("submit", async (evento) => {
    evento.preventDefault();

    const email = document.getElementById("email").value.trim();
    const senha = document.getElementById("senha").value.trim();

    mensagemLogin.textContent = "Verificando dados...";
    mensagemLogin.style.color = "#5c3b23";

    try {
        const response = await fetch(`${API_URL}/login`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ email, senha })
        });

        const resultado = await response.json();

        if (!response.ok) {
            mensagemLogin.textContent = resultado.erro || "Login inválido.";
            mensagemLogin.style.color = "#9b2c2c";
            return;
        }

        localStorage.setItem("admin_nome", resultado.usuario.nome);
        mensagemLogin.textContent = "Login realizado com sucesso! Redirecionando...";
        mensagemLogin.style.color = "#287a3e";

        setTimeout(() => {
            window.location.href = "admin.html";
        }, 700);
    } catch (error) {
        mensagemLogin.textContent = "Erro de conexão. Verifique se o backend está rodando.";
        mensagemLogin.style.color = "#9b2c2c";
    }
});
