import sqlite3


def create_database():

    connection = sqlite3.connect("authenticity.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_hash TEXT NOT NULL,
            perceptual_hash TEXT,
            metadata TEXT,
            creator TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            previous_hash TEXT NOT NULL,
            block_hash TEXT NOT NULL
        )
    """)

    # Check existing columns
    cursor.execute("PRAGMA table_info(files)")

    columns = [
        column[1]
        for column in cursor.fetchall()
    ]

    # Add pHash column if database is older
    if "perceptual_hash" not in columns:

        cursor.execute("""
            ALTER TABLE files
            ADD COLUMN perceptual_hash TEXT
        """)

    # Add metadata column
    if "metadata" not in columns:

        cursor.execute("""
            ALTER TABLE files
            ADD COLUMN metadata TEXT
        """)

    connection.commit()
    connection.close()


def save_file(
    file_hash,
    perceptual_hash,
    metadata,
    creator,
    timestamp,
    previous_hash,
    block_hash
):

    connection = sqlite3.connect("authenticity.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO files
        (
            file_hash,
            perceptual_hash,
            metadata,
            creator,
            timestamp,
            previous_hash,
            block_hash
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        file_hash,
        perceptual_hash,
        metadata,
        creator,
        timestamp,
        previous_hash,
        block_hash
    ))

    connection.commit()
    connection.close()


def get_all_files():

    connection = sqlite3.connect("authenticity.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            file_hash,
            perceptual_hash,
            metadata,
            creator,
            timestamp,
            previous_hash,
            block_hash
        FROM files
    """)

    records = cursor.fetchall()

    connection.close()

    return records


def file_exists(file_hash):

    connection = sqlite3.connect("authenticity.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id
        FROM files
        WHERE file_hash = ?
    """, (file_hash,))

    record = cursor.fetchone()

    connection.close()

    return record is not None


if __name__ == "__main__":

    create_database()

    print("Database created successfully!")