import sqlite3
from pathlib import Path


def criar_tabelas():
    """Cria tabelas mínimas (placeholder) para o app não quebrar."""
    # Banco local para exemplo
    db_path = Path(__file__).resolve().parent.parent / "projeto" / "app.db"
    db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()

    # Exemplo de tabela genérica
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS contatos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.commit()
    conn.close()

