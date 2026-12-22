import hashlib
import json
from datetime import datetime

from hashing import generate_hash
from perceptual_hash import generate_perceptual_hash, compare_hashes
from database import save_file, get_all_files, file_exists


class Block:

    def __init__(
        self,
        index,
        timestamp,
        file_hash,
        creator,
        previous_hash,
        perceptual_hash=None,
        metadata=None
    ):
        self.index = index
        self.timestamp = timestamp
        self.file_hash = file_hash
        self.perceptual_hash = perceptual_hash
        self.metadata = metadata
        self.creator = creator
        self.previous_hash = previous_hash

        self.hash = self.calculate_hash()

    def calculate_hash(self):

        metadata_json = (
            json.dumps(
                self.metadata,
                sort_keys=True
            )
            if self.metadata
            else ""
        )

        block_data = (
            str(self.index)
            + str(self.timestamp)
            + str(self.file_hash)
            + str(self.perceptual_hash)
            + metadata_json
            + str(self.creator)
            + str(self.previous_hash)
        )

        return hashlib.sha256(
            block_data.encode()
        ).hexdigest()

    def __str__(self):

        return f"""
Block #{self.index}

Creator:
{self.creator}

File Hash:
{self.file_hash}

Perceptual Hash:
{self.perceptual_hash}

Metadata:
{self.metadata}

Timestamp:
{self.timestamp}

Previous Hash:
{self.previous_hash}

Block Hash:
{self.hash}
"""


class Blockchain:

    def __init__(self):

        self.chain = []

        self.create_genesis_block()

        self.load_from_database()

    # ==========================================
    # GENESIS BLOCK
    # ==========================================

    def create_genesis_block(self):

        # Fixed values are used so that the
        # Genesis block is always identical.

        genesis_block = Block(
            0,
            "GENESIS_TIMESTAMP",
            "GENESIS",
            "SYSTEM",
            "0"
        )

        self.chain.append(genesis_block)

    # ==========================================
    # LOAD BLOCKCHAIN FROM DATABASE
    # ==========================================

    def load_from_database(self):

        records = get_all_files()

        for record in records:

            file_hash = record[0]
            perceptual_hash = record[1]
            metadata_json = record[2]
            creator = record[3]
            timestamp = record[4]
            previous_hash = record[5]
            block_hash = record[6]

            # Convert metadata JSON back to dictionary

            if metadata_json:

                try:

                    metadata = json.loads(
                        metadata_json
                    )

                except Exception:

                    metadata = None

            else:

                metadata = None

            block = Block(
                len(self.chain),
                timestamp,
                file_hash,
                creator,
                previous_hash,
                perceptual_hash,
                metadata
            )

            # IMPORTANT:
            # Use the hash stored in the database.

            block.hash = block_hash

            self.chain.append(block)

    # ==========================================
    # ADD NEW BLOCK
    # ==========================================

    def add_block(
        self,
        file_hash,
        perceptual_hash,
        metadata,
        creator
    ):

        previous_block = self.chain[-1]

        new_block = Block(
            len(self.chain),
            str(datetime.now()),
            file_hash,
            creator,
            previous_block.hash,
            perceptual_hash,
            metadata
        )

        self.chain.append(new_block)

        metadata_json = (
            json.dumps(
                metadata,
                sort_keys=True
            )
            if metadata
            else None
        )

        save_file(
            new_block.file_hash,
            new_block.perceptual_hash,
            metadata_json,
            new_block.creator,
            new_block.timestamp,
            new_block.previous_hash,
            new_block.hash
        )

        return new_block

    # ==========================================
    # EXACT FILE VERIFICATION
    # ==========================================

    def verify_file(self, file_hash):

        for block in self.chain:

            if block.file_hash == file_hash:

                return True, block

        return False, None

    # ==========================================
    # SIMILAR IMAGE SEARCH
    # ==========================================

    def find_similar_image(
        self,
        perceptual_hash,
        threshold=25
    ):

        best_match = None
        best_distance = None

        for block in self.chain:

            if block.index == 0:
                continue

            if block.perceptual_hash is None:
                continue

            try:

                distance = compare_hashes(
                    perceptual_hash,
                    block.perceptual_hash
                )

                if (
                    best_distance is None
                    or distance < best_distance
                ):

                    best_distance = distance
                    best_match = block

            except Exception:

                continue

        if best_match is None:

            return False, None, None

        if best_distance <= threshold:

            return (
                True,
                best_match,
                best_distance
            )

        return (
            False,
            best_match,
            best_distance
        )

    # ==========================================
    # BLOCKCHAIN INTEGRITY VERIFICATION
    # ==========================================

    def verify_blockchain_integrity(self):

        if len(self.chain) <= 1:

            return True, None

        # --------------------------------------
        # Check Genesis block
        # --------------------------------------

        genesis = self.chain[0]

        calculated_genesis_hash = (
            genesis.calculate_hash()
        )

        if calculated_genesis_hash != genesis.hash:

            return False, 0

        # --------------------------------------
        # Check every other block
        # --------------------------------------

        for i in range(1, len(self.chain)):

            current_block = self.chain[i]

            previous_block = self.chain[i - 1]

            # Check that current block points
            # to the correct previous block.

            if (
                current_block.previous_hash
                != previous_block.hash
            ):

                return False, current_block.index

            # Recalculate current block hash.

            calculated_hash = (
                current_block.calculate_hash()
            )

            # Compare with stored hash.

            if calculated_hash != current_block.hash:

                return False, current_block.index

        return True, None

    # ==========================================
    # DISPLAY BLOCKCHAIN
    # ==========================================

    def display_chain(self):

        for block in self.chain:

            print(block)


# ==============================================
# COMMAND LINE INTERFACE
# ==============================================

def main():

    blockchain = Blockchain()

    while True:

        print("\n==============================")
        print("AUTHENTICITY BLOCKCHAIN")
        print("==============================")

        print("1. Register File")
        print("2. Verify File")
        print("3. Display Blockchain")
        print("4. Verify Blockchain Integrity")
        print("5. Exit")

        choice = input(
            "\nEnter your choice: "
        )

        # --------------------------------------
        # REGISTER FILE
        # --------------------------------------

        if choice == "1":

            file_path = input(
                "Enter file path: "
            )

            try:

                file_hash = generate_hash(
                    file_path
                )

                if file_exists(file_hash):

                    print(
                        "\n⚠️ FILE ALREADY REGISTERED"
                    )

                    print(
                        "This exact file is already "
                        "present in the authenticity registry."
                    )

                    continue

                # Generate pHash

                perceptual_hash = None

                try:

                    perceptual_hash = (
                        generate_perceptual_hash(
                            file_path
                        )
                    )

                except Exception:

                    perceptual_hash = None

                creator = "Harshith"

                metadata = None

                new_block = blockchain.add_block(
                    file_hash,
                    perceptual_hash,
                    metadata,
                    creator
                )

                print(
                    "\n✅ FILE REGISTERED SUCCESSFULLY"
                )

                print(new_block)

            except FileNotFoundError:

                print(
                    "\n❌ FILE NOT FOUND"
                )

        # --------------------------------------
        # VERIFY FILE
        # --------------------------------------

        elif choice == "2":

            file_path = input(
                "Enter file path: "
            )

            try:

                file_hash = generate_hash(
                    file_path
                )

                found, block = (
                    blockchain.verify_file(
                        file_hash
                    )
                )

                if found:

                    print(
                        "\n🟢 FILE VERIFIED"
                    )

                    print(block)

                else:

                    print(
                        "\n🟡 FILE NOT REGISTERED"
                    )

            except FileNotFoundError:

                print(
                    "\n❌ FILE NOT FOUND"
                )

        # --------------------------------------
        # DISPLAY BLOCKCHAIN
        # --------------------------------------

        elif choice == "3":

            blockchain.display_chain()

        # --------------------------------------
        # VERIFY BLOCKCHAIN
        # --------------------------------------

        elif choice == "4":

            valid, invalid_block = (
                blockchain.verify_blockchain_integrity()
            )

            if valid:

                print(
                    "\n🟢 BLOCKCHAIN INTEGRITY VERIFIED"
                )

                print(
                    "No tampering was detected."
                )

            else:

                print(
                    "\n🔴 BLOCKCHAIN INTEGRITY FAILED"
                )

                print(
                    f"Problem detected at Block #{invalid_block}"
                )

        # --------------------------------------
        # EXIT
        # --------------------------------------

        elif choice == "5":

            print(
                "\nExiting..."
            )

            break

        else:

            print(
                "\n❌ Invalid choice."
            )


if __name__ == "__main__":

    main()