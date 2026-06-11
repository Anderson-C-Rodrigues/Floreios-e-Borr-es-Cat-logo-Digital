async function carregarDestaques() {
    const container = document.getElementById("livros-destaque");

    try {
        const response = await fetch(`${API_URL}/livros`);
        const livros = await response.json();

        container.innerHTML = "";

        livros.slice(0, 4).forEach((livro) => {
            container.innerHTML += `
                <article class="livro-card">
                    <img src="${livro.imagem || imagemPadrao()}" alt="${livro.titulo}">
                    <div class="livro-info">
                        <small>${livro.categoria || "Sem categoria"}</small>
                        <h3>${livro.titulo}</h3>
                        <p>${livro.autor}</p>
                        <p class="preco">R$ ${formatarPreco(livro.preco)}</p>
                        <a class="btn-card" href="detalhes.html?id=${livro.id}">Ver detalhes</a>
                    </div>
                </article>
            `;
        });
    } catch (error) {
        container.innerHTML = "<p class='mensagem'>Não foi possível carregar os destaques. Verifique se o backend está rodando.</p>";
    }
}

carregarDestaques();
