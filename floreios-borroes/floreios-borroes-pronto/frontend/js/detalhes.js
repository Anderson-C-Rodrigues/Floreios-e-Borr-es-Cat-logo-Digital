const params = new URLSearchParams(window.location.search);
const livroId = params.get("id");

async function carregarLivro() {
    if (!livroId) {
        document.querySelector(".detalhes-info").innerHTML = "<p>Livro não informado.</p>";
        return;
    }

    try {
        const response = await fetch(`${API_URL}/livros/${livroId}`);

        if (!response.ok) {
            throw new Error("Livro não encontrado");
        }

        const livro = await response.json();

        document.getElementById("imagemLivro").src = livro.imagem || imagemPadrao();
        document.getElementById("tituloLivro").textContent = livro.titulo || "Sem título";
        document.getElementById("autorLivro").textContent = livro.autor || "Não informado";
        document.getElementById("isbnLivro").textContent = livro.isbn || "Não informado";
        document.getElementById("editoraLivro").textContent = livro.editora || "Não informada";
        document.getElementById("anoLivro").textContent = livro.ano_publicacao || "Não informado";
        document.getElementById("categoriaLivro").textContent = livro.categoria || "Sem categoria";
        document.getElementById("precoLivro").textContent = formatarPreco(livro.preco);
        document.getElementById("estoqueLivro").textContent = Number(livro.estoque) > 0 ? `${livro.estoque} unidade(s)` : "Indisponível";
        document.getElementById("descricaoLivro").textContent = livro.descricao || "Sem descrição cadastrada.";
    } catch (error) {
        document.querySelector(".detalhes-info").innerHTML = "<p>Não foi possível carregar os detalhes do livro.</p><a class='botao' href='catalogo.html'>Voltar</a>";
    }
}

carregarLivro();
