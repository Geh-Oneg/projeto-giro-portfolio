import sqlite3


def inicializar_banco():
    conn = sqlite3.connect("banco.db")
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            endereco TEXT,
            telefone TEXT,
            email TEXT,
            cep TEXT,
            cidade TEXT,
            estado TEXT
        );

        CREATE TABLE IF NOT EXISTS motos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            modelo TEXT NOT NULL,
            ano TEXT NOT NULL,
            cor TEXT NOT NULL,
            chassi TEXT NOT NULL,
            placa TEXT NOT NULL,
            observacoes TEXT
        );

        CREATE TABLE IF NOT EXISTS ordens_servico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_oficina TEXT,
            cnpj TEXT,
            endereco_oficina TEXT,
            telefone_oficina TEXT,
            nome_cliente TEXT,
            telefone_cliente TEXT,
            endereco_cliente TEXT,
            email_cliente TEXT,
            marca TEXT,
            modelo TEXT,
            ano TEXT,
            cor TEXT,
            placa TEXT,
            quilometragem TEXT,
            chassi TEXT,
            problema TEXT,
            servicos_pecas TEXT,
            mao_obra TEXT,
            total TEXT,
            forma_pagamento TEXT,
            garantia TEXT,
            data_entrada TEXT,
            data_prevista TEXT,
            status TEXT,
            observacoes TEXT
        );
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    inicializar_banco()
    print("Banco de dados inicializado com sucesso!")