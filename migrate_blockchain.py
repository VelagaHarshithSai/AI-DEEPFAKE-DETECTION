import json
import sqlite3

from database import get_all_files
from blockchain import Block


def migrate_blockchain():

    print("\n==============================")
    print("FINAL BLOCKCHAIN MIGRATION")
    print("==============================")

    # --------------------------------------
    # Read all existing records
    # --------------------------------------

    records = get_all_files()

    if not records:

        print("\nNo registered files found.")
        return

    print(
        f"\nFound {len(records)} database records."
    )

    # --------------------------------------
    # Remove duplicate registrations
    # --------------------------------------

    unique_records = []
    seen_hashes = set()

    duplicate_count = 0

    for record in records:

        file_hash = record[0]

        if file_hash in seen_hashes:

            duplicate_count += 1

            print(
                f"Duplicate found: {file_hash}"
            )

            continue

        seen_hashes.add(file_hash)

        unique_records.append(record)

    print(
        f"\nUnique registrations: "
        f"{len(unique_records)}"
    )

    print(
        f"Duplicate registrations removed: "
        f"{duplicate_count}"
    )

    # --------------------------------------
    # Create deterministic Genesis
    # --------------------------------------

    genesis = Block(
        0,
        "GENESIS_TIMESTAMP",
        "GENESIS",
        "SYSTEM",
        "0"
    )

    previous_hash = genesis.hash

    rebuilt_records = []

    # --------------------------------------
    # Rebuild chain
    # --------------------------------------

    for index, record in enumerate(
        unique_records,
        start=1
    ):

        file_hash = record[0]
        perceptual_hash = record[1]
        metadata_json = record[2]
        creator = record[3]
        timestamp = record[4]

        # Convert metadata JSON to dictionary

        if metadata_json:

            try:

                metadata = json.loads(
                    metadata_json
                )

            except Exception:

                metadata = None

        else:

            metadata = None

        # Create new block

        block = Block(
            index,
            timestamp,
            file_hash,
            creator,
            previous_hash,
            perceptual_hash,
            metadata
        )

        rebuilt_records.append(
            {
                "file_hash": file_hash,
                "perceptual_hash": perceptual_hash,
                "metadata": metadata_json,
                "creator": creator,
                "timestamp": timestamp,
                "previous_hash": block.previous_hash,
                "block_hash": block.hash
            }
        )

        previous_hash = block.hash

        print(
            f"Rebuilt Block #{index}"
        )

    # --------------------------------------
    # Update database safely
    # --------------------------------------

    connection = sqlite3.connect(
        "authenticity.db"
    )

    cursor = connection.cursor()

    # Remove all existing registry rows.
    #
    # This does NOT delete your actual files.
    # It only rebuilds the registry records.

    cursor.execute(
        "DELETE FROM files"
    )

    # Insert rebuilt records

    for record in rebuilt_records:

        cursor.execute(
            """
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
            """,
            (
                record["file_hash"],
                record["perceptual_hash"],
                record["metadata"],
                record["creator"],
                record["timestamp"],
                record["previous_hash"],
                record["block_hash"]
            )
        )

    connection.commit()
    connection.close()

    # --------------------------------------
    # Final message
    # --------------------------------------

    print("\n==============================")
    print("MIGRATION COMPLETE")
    print("==============================")

    print(
        f"\nFinal registered files: "
        f"{len(rebuilt_records)}"
    )

    print(
        "Duplicate registrations removed."
    )

    print(
        "All block links rebuilt."
    )

    print(
        "Genesis and block hashes rebuilt."
    )

    print(
        "\nNow test blockchain integrity."
    )


if __name__ == "__main__":

    migrate_blockchain()