import sqlite3 as s3

                                                                ##BANCO DE DADOS NA ESCOLA DE DEVS (@Fabricadeprogramadores...💓)


banco = s3.connect('dados_de_Biblioteca.db')

cursor = banco.cursor()
                                ##ALUNOS                                         ##APENAS CRIEI A TABELA DOS {ALUN0S}
cursor.execute("""
        CREATE TABLE IF NOT EXISTS Alunos (
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            Nome TEXT,
            Email TEXT,
            Idade INTERGE
        )
    """)
## ✅
                                                                        ##INSET:
cursor.execute("""INSERT INTO Alunos (Id, Nome, Email, Idade) VALUES (12243352, luanara, luara.com.bomdiacia, 18)""") ##PODE INSERIR-{INSERT} O (NOME, ID, EMAIL, IDADE) QUE VOCÊ QUISER👎🙃
cursor.execute("""INSERT INTO Alunos (Id, Nome, Email, Idade) VALUES (343243, roberto, slk_numcompensa, 19 )""") ##PODE USAR O (NOME, ID, EMAIL, IDADE) QUE VOCÊ QUISER👎🙃
## ✅

                                                                        ##UPDAE:
cursor.execute("UPDATE Alunos SET Nome = luanara WHERE Nome = luara ") ##ESSA PARTE É PARA MUDAR O "NOME" QUE EU "ERREI" PARA O CERTO...✏️
## ✅
## SELECIONAR PARA LISTAR TODOS OS ALUNOS
cursor.execute("SELECT * FROM Alunos ") ##USADO EM CHAMADAS, TALVEZ...
print(cursor.fetchall("👍"))
## ✅ 

## CELECIONAR UMA PESSOA EM ESPECIFIOCO(VOU USAR O ID MAS EX: VC PODE USAR PARA A MEDIA DE ALUNO QUE TIRARAM MAIS 5,00B 🤔💭)

cursor.execute("SELECT * FROM Alunos WHERE id = 343243") ## REALMENTE SERIA BOM FAZER ISSO PARA UM PROFESSOR...(dinheiro? 🤔💭 )
print(cursor.fetchall("👍"))
## ✅ 

cursor.execute("DELETE FROM Alunos WHERE id = 12243352") ## DENOVO EU VOU USAR O ID MAS VOCÊ PODE FAZER COM OUTRA COISA, POREM ID É CERTEIRO...
banco.commit("FOI 👍")
banco.close()

                                                    
                                                    ##(COMMIT, SÓ CHARME KK), VAI MOSTRA QUEM VC APAGOU
