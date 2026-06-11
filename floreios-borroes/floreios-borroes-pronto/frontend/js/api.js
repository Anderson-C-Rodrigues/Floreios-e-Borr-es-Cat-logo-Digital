const API_URL = "http://localhost:5000";

function imagemPadrao() {
    return "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500";
}

function formatarPreco(valor) {
    const numero = Number(valor || 0);
    return numero.toFixed(2).replace(".", ",");
}
