DROP TABLE IF EXISTS livros CASCADE;
DROP TABLE IF EXISTS categorias CASCADE;
DROP TABLE IF EXISTS usuarios CASCADE;

CREATE TABLE categorias (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE livros (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    autor VARCHAR(255) NOT NULL,
    isbn VARCHAR(30) UNIQUE,
    editora VARCHAR(150),
    ano_publicacao INTEGER,
    descricao TEXT,
    preco NUMERIC(10,2) NOT NULL DEFAULT 0,
    estoque INTEGER NOT NULL DEFAULT 0,
    imagem TEXT,
    categoria_id INTEGER REFERENCES categorias(id) ON DELETE SET NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL,
    tipo VARCHAR(20) NOT NULL DEFAULT 'cliente'
);

INSERT INTO categorias (nome) VALUES
('Ficção'),
('Não Ficção'),
('Clássicos'),
('Acadêmicos'),
('Fantasia'),
('Romance');

INSERT INTO livros
(titulo, autor, isbn, editora, ano_publicacao, descricao, preco, estoque, imagem, categoria_id)
VALUES
(
    'Dom Casmurro',
    'Machado de Assis',
    '9788535910663',
    'Editora Exemplo',
    1899,
    'Um dos maiores clássicos da literatura brasileira, narrado por Bento Santiago, que revisita sua juventude e seu relacionamento com Capitu.',
    39.90,
    12,
    'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=500',
    3
),
(
    '1984',
    'George Orwell',
    '9780451524935',
    'Companhia das Letras',
    1949,
    'Romance distópico que apresenta uma sociedade controlada pela vigilância, manipulação da informação e repressão política.',
    49.90,
    8,
    'https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=500',
    1
),
(
    'O Pequeno Príncipe',
    'Antoine de Saint-Exupéry',
    '9788595081512',
    'HarperCollins',
    1943,
    'Uma obra poética e filosófica que reflete sobre amizade, amor, infância e a forma como os adultos enxergam o mundo.',
    34.90,
    20,
    'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500',
    1
),
(
    'A Revolução dos Bichos',
    'George Orwell',
    '9788535909555',
    'Companhia das Letras',
    1945,
    'Uma fábula política sobre poder, corrupção e manipulação social, representada por animais em uma fazenda.',
    42.50,
    5,
    'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=500',
    1
);

INSERT INTO usuarios (nome, email, senha, tipo)
VALUES ('Administrador', 'admin@floreioseborroes.com', '123456', 'admin');
