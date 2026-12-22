from PIL import Image
from PIL.ExifTags import TAGS


# ============================================================
# EXTRACT IMAGE METADATA
# ============================================================

def extract_image_metadata(image_path):

    metadata = {
        "Format": "Unknown",
        "Width": "Unknown",
        "Height": "Unknown",
        "Color Mode": "Unknown",
        "EXIF Available": False,
        "Camera Make": "Not available",
        "Camera Model": "Not available",
        "Date Taken": "Not available",
        "Software": "Not available",
        "GPS Information": "Not available"
    }

    try:

        image = Image.open(image_path)

        # ----------------------------------------------------
        # BASIC IMAGE INFORMATION
        # ----------------------------------------------------

        metadata["Format"] = image.format
        metadata["Width"] = image.width
        metadata["Height"] = image.height
        metadata["Color Mode"] = image.mode

        # ----------------------------------------------------
        # EXIF DATA
        # ----------------------------------------------------

        exif_data = image.getexif()

        if exif_data:

            metadata["EXIF Available"] = True

            for tag_id, value in exif_data.items():

                tag_name = TAGS.get(
                    tag_id,
                    str(tag_id)
                )

                # Skip large binary values
                if isinstance(value, bytes):
                    continue

                value = str(value)

                # ------------------------------------------------
                # CAMERA MAKE
                # ------------------------------------------------

                if tag_name == "Make":

                    metadata["Camera Make"] = value

                # ------------------------------------------------
                # CAMERA MODEL
                # ------------------------------------------------

                elif tag_name == "Model":

                    metadata["Camera Model"] = value

                # ------------------------------------------------
                # DATE
                # ------------------------------------------------

                elif tag_name in [
                    "DateTimeOriginal",
                    "DateTimeDigitized"
                ]:

                    metadata["Date Taken"] = value

                # ------------------------------------------------
                # SOFTWARE
                # ------------------------------------------------

                elif tag_name == "Software":

                    metadata["Software"] = value

                # ------------------------------------------------
                # GPS
                # ------------------------------------------------

                elif tag_name == "GPSInfo":

                    metadata["GPS Information"] = value

        return metadata

    except Exception as e:

        metadata["Error"] = str(e)

        return metadata


# ============================================================
# DISPLAY METADATA
# ============================================================

def display_metadata(metadata):

    print("\n===================================")
    print("        IMAGE INFORMATION")
    print("===================================")

    print(
        "Format:",
        metadata["Format"]
    )

    print(
        "Width:",
        metadata["Width"]
    )

    print(
        "Height:",
        metadata["Height"]
    )

    print(
        "Color Mode:",
        metadata["Color Mode"]
    )

    print("\n===================================")
    print("        EXIF INFORMATION")
    print("===================================")

    print(
        "EXIF Available:",
        metadata["EXIF Available"]
    )

    print(
        "Camera Make:",
        metadata["Camera Make"]
    )

    print(
        "Camera Model:",
        metadata["Camera Model"]
    )

    print(
        "Date Taken:",
        metadata["Date Taken"]
    )

    print(
        "Software:",
        metadata["Software"]
    )

    print(
        "GPS Information:",
        metadata["GPS Information"]
    )


# ============================================================
# TEST PROGRAM
# ============================================================

if __name__ == "__main__":

    image_path = input(
        "Enter image path: "
    ).strip().strip('"')

    metadata = extract_image_metadata(
        image_path
    )

    display_metadata(
        metadata
    )