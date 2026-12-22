import os
from perceptual_hash import generate_perceptual_hash, compare_hashes


# ============================================================
# CONFIGURATION
# ============================================================

REAL_FOLDER = r"C:\Users\hsaiv\OneDrive\Desktop\Deepfake-Authenticity-Network\CIFAKE\test\REAL"

FAKE_FOLDER = r"C:\Users\hsaiv\OneDrive\Desktop\Deepfake-Authenticity-Network\CIFAKE\test\FAKE"


# Number of images to test
NUMBER_OF_IMAGES = 10


# ============================================================
# GET IMAGE FILES
# ============================================================

def get_images(folder, count):

    files = []

    for file in os.listdir(folder):

        if file.lower().endswith(
            (".jpg", ".jpeg", ".png")
        ):

            files.append(
                os.path.join(folder, file)
            )

    return files[:count]


# ============================================================
# LOAD IMAGES
# ============================================================

real_images = get_images(
    REAL_FOLDER,
    NUMBER_OF_IMAGES
)

fake_images = get_images(
    FAKE_FOLDER,
    NUMBER_OF_IMAGES
)


print("==========================================")
print("       MULTI-IMAGE pHASH CALIBRATION")
print("==========================================")

print(
    "\nReal images found:",
    len(real_images)
)

print(
    "Fake images found:",
    len(fake_images)
)


# ============================================================
# GENERATE pHASHES
# ============================================================

real_hashes = []

fake_hashes = []


print("\nGenerating REAL image hashes...")

for image in real_images:

    try:

        phash = generate_perceptual_hash(
            image
        )

        real_hashes.append(
            (image, phash)
        )

    except Exception as e:

        print(
            "Error:",
            image,
            e
        )


print("\nGenerating FAKE image hashes...")

for image in fake_images:

    try:

        phash = generate_perceptual_hash(
            image
        )

        fake_hashes.append(
            (image, phash)
        )

    except Exception as e:

        print(
            "Error:",
            image,
            e
        )


# ============================================================
# REAL vs REAL
# ============================================================

print("\n==========================================")
print("             REAL vs REAL")
print("==========================================")


real_real_distances = []


for i in range(len(real_hashes)):

    for j in range(i + 1, len(real_hashes)):

        distance = compare_hashes(
            real_hashes[i][1],
            real_hashes[j][1]
        )

        real_real_distances.append(
            distance
        )

        print(
            f"Image {i + 1} vs Image {j + 1}:",
            distance
        )


# ============================================================
# REAL vs FAKE
# ============================================================

print("\n==========================================")
print("             REAL vs FAKE")
print("==========================================")


real_fake_distances = []


for i in range(len(real_hashes)):

    for j in range(len(fake_hashes)):

        distance = compare_hashes(
            real_hashes[i][1],
            fake_hashes[j][1]
        )

        real_fake_distances.append(
            distance
        )


# ============================================================
# STATISTICS
# ============================================================

print("\n==========================================")
print("              RESULTS")
print("==========================================")


if real_real_distances:

    print(
        "\nREAL vs REAL"
    )

    print(
        "Minimum distance:",
        min(real_real_distances)
    )

    print(
        "Maximum distance:",
        max(real_real_distances)
    )

    print(
        "Average distance:",
        sum(real_real_distances)
        / len(real_real_distances)
    )


if real_fake_distances:

    print(
        "\nREAL vs FAKE"
    )

    print(
        "Minimum distance:",
        min(real_fake_distances)
    )

    print(
        "Maximum distance:",
        max(real_fake_distances)
    )

    print(
        "Average distance:",
        sum(real_fake_distances)
        / len(real_fake_distances)
    )


# ============================================================
# THRESHOLD TESTING
# ============================================================

thresholds = [
    10,
    15,
    20,
    25,
    30
]


print("\n==========================================")
print("          THRESHOLD ANALYSIS")
print("==========================================")


for threshold in thresholds:

    real_similar_count = 0

    real_fake_similar_count = 0


    # ----------------------------------------
    # REAL vs REAL
    # ----------------------------------------

    for distance in real_real_distances:

        if distance <= threshold:

            real_similar_count += 1


    # ----------------------------------------
    # REAL vs FAKE
    # ----------------------------------------

    for distance in real_fake_distances:

        if distance <= threshold:

            real_fake_similar_count += 1


    print(
        f"\nThreshold: {threshold}"
    )

    print(
        "REAL-REAL pairs considered similar:",
        real_similar_count,
        "/",
        len(real_real_distances)
    )

    print(
        "REAL-FAKE pairs considered similar:",
        real_fake_similar_count,
        "/",
        len(real_fake_distances)
    )


# ============================================================
# FINAL MESSAGE
# ============================================================

print("\n==========================================")
print("              CALIBRATION DONE")
print("==========================================")

print(
    "\nUse these results to select a threshold "
    "that identifies genuinely similar images "
    "while avoiding unrelated images."
)