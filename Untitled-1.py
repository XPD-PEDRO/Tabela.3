import sqlite3

conexao = sqlite3.connect("database.db")
conexao.execute("PRAGMA foreign_keys = ON")

cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS Cliente (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome VARCHAR(50) NOT NULL,
               email VARCHAR(50) NOT NULL
               )""")

#INSERIR

cursor.execute("""INSERT INTO Cliente(nome, email) VALUES
                ('Vitorio','user11@gmail.com'),

               ('Pedro', 'user15@gmail.com'),

               ('Luciano', 'user14@gmail.com'),

               ('Victor', 'user13@gmail.com'),
               
               ('Renan', 'user12@gmail.com')""")



cursor.execute("""CREATE TABLE IF NOT EXISTS Produto (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome VARCHAR(50) NOT NULL,
               preco VARCHAR(50) NOT NULL,
               estoque VARCHAR(50) NOT NULL
               )""")

cursor.execute("""INSERT INTO Produto(nome,preco,estoque) VALUES
               ('Pano do Vasco','10.00','50'),

               ('Pano do Flamengo', '15.00','30'),

               ('Pano do Corinthians', '20.00','20'),

               ('Pano do São Paulo', '25.00','10'),
               
               ('Pano do Palmeiras', '300.00','5')""")


#Outra tabela
cursor.execute("""CREATE TABLE IF NOT EXISTS Venda (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome VARCHAR(50) NOT NULL,
               idCliente INTEGER,
               dataVenda DATE,
               total VARCHAR(50) NOT NULL,
               FOREIGN KEY (idCliente) REFERENCES Cliente(id))
               """)

cursor.execute("""INSERT INTO Venda(nome, idCliente, total, datavenda) VALUES
               ('Pano do Flamengo', 1, '10.00', '2023-01-01'),
               ('Pano do Corinthians', 2, '15.00', '2023-01-02'),
               ('Pano do São Paulo', 3, '25.00', '2023-01-03')""")


#Update
cursor.execute("""UPDATE Cliente SET nome = 'Lucas' WHERE id = 1""")

cursor.execute("""UPDATE Produto SET preco = '12.00' WHERE id = 1""")

cursor.execute("""UPDATE Produto SET estoque = '49' WHERE id = 1""")

####duplicar
conexao.commit()

query = cursor.execute("SELECT * FROM Cliente")
print(query.fetchall())

queryProduto = cursor.execute("SELECT * FROM Produto")
print(queryProduto.fetchall())

queryNomeePreco = cursor.execute("SELECT nome, preco FROM Produto")
print(queryNomeePreco.fetchall())

queryProdutocem = cursor.execute("SELECT nome, preco FROM Produto WHERE preco > 100")
print(queryProdutocem.fetchall())

queryClientenome = cursor.execute("SELECT nome FROM Cliente ORDER BY nome")
print(queryClientenome.fetchall())
