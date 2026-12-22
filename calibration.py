import os
from perceptual_hash import generate_perceptual_hash, compare_hashes


# ============================================================
# CHANGE THESE PATHS
# ============================================================

original_image = r"C:\Users\hsaiv\OneDrive\Desktop\Deepfake-Authenticity-Network\CIFAKE\test\REAL\0000 (4).jpg"

modified_image = r"C:\Users\hsaiv\OneDrive\Desktop\test\0000_modified.jpg"

different_image = r"C:\Users\hsaiv\OneDrive\Desktop\Deepfake-Authenticity-Network\CIFAKE\test\REAL\0001 (4).jpg"


# ============================================================
# GENERATE pHASHES
# ============================================================

print("Generating perceptual hashes...\n")


hash_original = generate_perceptual_hash(
    original_image
)

hash_modified = generate_perceptual_hash(
    modified_image
)

hash_different = generate_perceptual_hash(
    different_image
)


# ============================================================
# CALCULATE DISTANCES
# ============================================================

distance_same = compare_hashes(
    hash_original,
    hash_original
)

distance_modified = compare_hashes(
    hash_original,
    hash_modified
)

distance_different = compare_hashes(
    hash_original,
    hash_different
)


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("Original Image:")
print(hash_original)

print("\nModified Image:")
print(hash_modified)

print("\nDifferent Image:")
print(hash_different)


print("\n===================================")
print("        pHASH CALIBRATION")
print("===================================")

print(
    "\nSame image distance:",
    distance_same
)

print(
    "Modified image distance:",
    distance_modified
)

print(
    "Different image distance:",
    distance_different
)


# ============================================================
# TEST DIFFERENT THRESHOLDS
# ============================================================

thresholds = [5, 10, 15, 20, 25, 30]


print("\n===================================")
print("        THRESHOLD ANALYSIS")
print("===================================")

for threshold in thresholds:

    modified_match = (
        distance_modified <= threshold
    )

    different_match = (
        distance_different <= threshold
    )

    print(
        f"\nThreshold: {threshold}"
    )

    print(
        "Modified image considered similar:",
        modified_match
    )

    print(
        "Different image considered similar:",
        different_match
    )
    