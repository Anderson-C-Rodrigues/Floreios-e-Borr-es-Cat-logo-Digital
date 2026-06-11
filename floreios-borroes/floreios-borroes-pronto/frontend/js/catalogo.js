async function carregarCategorias() {
    const select = document.getElementById("categoria");

    try {
        const response = await fetch(`${API_URL}/categorias`);
        const categorias = await response.json();

        categorias.forEach((categoria) => {
            select.innerHTML += `<option value="${categoria.nome}">${categoria.nome}</option>`;
        });
    } catch (error) {
        console.error("Erro ao carregar categorias", error);
    }
}

async function carregarLivros(url = `${API_URL}/livros`) {
    const container = document.getElementById("lista-livros");
    const mensagem = document.getElementById("mensagem-catalogo");

    try {
        mensagem.textContent = "Carregando livros...";
        const response = await fetch(url);
        const livros = await response.json();

        renderizarLivros(livros);
        mensagem.textContent = livros.length ? "" : "Nenhum livro encontrado.";
    } catch (error) {
        container.innerHTML = "";
        mensagem.textContent = "Erro ao carregar livros. Verifique se o backend Flask está rodando.";
    }
}

function renderizarLivros(livros) {
    const container = document.getElementById("lista-livros");
    container.innerHTML = "";

    livros.forEach((livro) => {
        const disponivel = Number(livro.estoque) > 0;
        const classeEstoque = disponivel ? "estoque" : "estoque indisponivel";
        const textoEstoque = disponivel ? `Disponível (${livro.estoque})` : "Indisponível";

        container.innerHTML += `
            <article class="livro-card">
                <img src="${livro.imagem || imagemPadrao()}" alt="${livro.titulo}">
                <div class="livro-info">
                    <small>${livro.categoria || "Sem categoria"}</small>
                    <h3>${livro.titulo}</h3>
                    <p>${livro.autor}</p>
                    <p class="preco">R$ ${formatarPreco(livro.preco)}</p>
                    <span class="${classeEstoque}">${textoEstoque}</span>
                    <a href="detalhes.html?id=${livro.id}" class="btn-card">Ver detalhes</a>
                </div>
            </article>
        `;
    });
}

function buscarLivros() {
    const busca = document.getElementById("busca").value.trim();
    const categoria = document.getElementById("categoria").value;
    const params = new URLSearchParams();

    if (busca) params.append("busca", busca);
    if (categoria) params.append("categoria", categoria);

    carregarLivros(`${API_URL}/livros?${params.toString()}`);
}

function limparBusca() {
    document.getElementById("busca").value = "";
    document.getElementById("categoria").value = "";
    carregarLivros();
}

carregarCategorias();
carregarLivros();
