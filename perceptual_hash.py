from PIL import Image
import imagehash


def generate_perceptual_hash(image_path):
    image = Image.open(image_path)
    phash = imagehash.phash(image)
    return str(phash)


def compare_hashes(hash1, hash2):
    hash1 = imagehash.hex_to_hash(hash1)
    hash2 = imagehash.hex_to_hash(hash2)

    return hash1 - hash2


if __name__ == "__main__":

    image1 = input("Enter first image path: ").strip().strip('"')
    image2 = input("Enter second image path: ").strip().strip('"')

    try:
        hash1 = generate_perceptual_hash(image1)
        hash2 = generate_perceptual_hash(image2)

        distance = compare_hashes(hash1, hash2)

        print("\nImage 1 pHash:")
        print(hash1)

        print("\nImage 2 pHash:")
        print(hash2)

        print("\nPerceptual Hash Distance:")
        print(distance)

        if distance <= 5:
            print("\n🟢 Images are highly similar.")
        elif distance <= 10:
            print("\n🟡 Images are somewhat similar.")
        else:
            print("\n🔴 Images are significantly different.")

    except FileNotFoundError:
        print("\n❌ File not found.")

    except Exception as e:
        print("\n❌ Error:", e)