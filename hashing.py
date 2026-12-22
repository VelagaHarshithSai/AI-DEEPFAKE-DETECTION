import hashlib


# ==========================================
# GENERATE HASH FROM FILE PATH
# ==========================================

def generate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while chunk := file.read(4096):

            sha256.update(chunk)

    return sha256.hexdigest()


# ==========================================
# GENERATE HASH FROM FILE BYTES
# ==========================================

def generate_hash_from_bytes(file_bytes):

    return hashlib.sha256(file_bytes).hexdigest()


# ==========================================
# TEST THE HASHING FUNCTION
# ==========================================

if __name__ == "__main__":

    file_path = input("Enter file path: ")

    try:

        file_hash = generate_hash(file_path)

        print("\nSHA-256 Hash:")
        print(file_hash)

    except FileNotFoundError:

        print("\n❌ File not found.")
        print("Please check the file path.")