const form = document.getElementById("livroForm");
const mensagemAdmin = document.getElementById("mensagemAdmin");

async function carregarCategoriasAdmin() {
    const select = document.getElementById("categoria_id");

    try {
        const response = await fetch(`${API_URL}/categorias`);
        const categorias = await response.json();

        select.innerHTML = '<option value="">Selecione uma categoria</option>';

        categorias.forEach((categoria) => {
            select.innerHTML += `<option value="${categoria.id}">${categoria.nome}</option>`;
        });
    } catch (error) {
        select.innerHTML = '<option value="">Erro ao carregar categorias</option>';
    }
}

async function listarLivrosAdmin() {
    const container = document.getElementById("listaAdmin");

    try {
        mensagemAdmin.textContent = "Carregando livros...";
        const response = await fetch(`${API_URL}/livros`);
        const livros = await response.json();

        container.innerHTML = "";
        mensagemAdmin.textContent = livros.length ? "" : "Nenhum livro cadastrado.";

        livros.forEach((livro) => {
            container.innerHTML += `
                <article class="admin-card">
                    <img src="${livro.imagem || imagemPadrao()}" alt="${livro.titulo}">
                    <div>
                        <h3>${livro.titulo}</h3>
                        <p><strong>Autor:</strong> ${livro.autor}</p>
                        <p><strong>Categoria:</strong> ${livro.categoria || "Sem categoria"}</p>
                        <p><strong>Preço:</strong> R$ ${formatarPreco(livro.preco)} | <strong>Estoque:</strong> ${livro.estoque}</p>
                    </div>
                    <div class="admin-card-acoes">
                        <button class="botao botao-claro" onclick="editarLivro(${livro.id})">Editar</button>
                        <button class="botao" onclick="deletarLivro(${livro.id})">Excluir</button>
                    </div>
                </article>
            `;
        });
    } catch (error) {
        mensagemAdmin.textContent = "Erro ao carregar livros. Verifique se o backend está rodando.";
    }
}

form.addEventListener("submit", async (evento) => {
    evento.preventDefault();

    const id = document.getElementById("livroId").value;

    const livro = {
        titulo: document.getElementById("titulo").value,
        autor: document.getElementById("autor").value,
        isbn: document.getElementById("isbn").value,
        editora: document.getElementById("editora").value,
        ano_publicacao: document.getElementById("ano_publicacao").value,
        descricao: document.getElementById("descricao").value,
        preco: document.getElementById("preco").value,
        estoque: document.getElementById("estoque").value,
        imagem: document.getElementById("imagem").value,
        categoria_id: document.getElementById("categoria_id").value
    };

    const url = id ? `${API_URL}/admin/livros/${id}` : `${API_URL}/admin/livros`;
    const method = id ? "PUT" : "POST";

    try {
        const response = await fetch(url, {
            method,
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(livro)
        });

        const resultado = await response.json();

        if (!response.ok) {
            mensagemAdmin.textContent = resultado.erro || "Erro ao salvar livro.";
            return;
        }

        mensagemAdmin.textContent = resultado.mensagem;
        limparFormulario();
        listarLivrosAdmin();
    } catch (error) {
        mensagemAdmin.textContent = "Erro de conexão com o backend.";
    }
});

async function editarLivro(id) {
    try {
        const response = await fetch(`${API_URL}/livros/${id}`);
        const livro = await response.json();

        document.getElementById("livroId").value = livro.id;
        document.getElementById("titulo").value = livro.titulo || "";
        document.getElementById("autor").value = livro.autor || "";
        document.getElementById("isbn").value = livro.isbn || "";
        document.getElementById("editora").value = livro.editora || "";
        document.getElementById("ano_publicacao").value = livro.ano_publicacao || "";
        document.getElementById("descricao").value = livro.descricao || "";
        document.getElementById("preco").value = livro.preco || "";
        document.getElementById("estoque").value = livro.estoque || "";
        document.getElementById("imagem").value = livro.imagem || "";
        document.getElementById("categoria_id").value = livro.categoria_id || "";

        window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (error) {
        mensagemAdmin.textContent = "Erro ao carregar livro para edição.";
    }
}

async function deletarLivro(id) {
    const confirmar = confirm("Deseja realmente excluir este livro?");

    if (!confirmar) return;

    try {
        const response = await fetch(`${API_URL}/admin/livros/${id}`, {
            method: "DELETE"
        });

        const resultado = await response.json();
        mensagemAdmin.textContent = resultado.mensagem || resultado.erro;
        listarLivrosAdmin();
    } catch (error) {
        mensagemAdmin.textContent = "Erro ao excluir livro.";
    }
}

function limparFormulario() {
    form.reset();
    document.getElementById("livroId").value = "";
}

carregarCategoriasAdmin();
listarLivrosAdmin();
