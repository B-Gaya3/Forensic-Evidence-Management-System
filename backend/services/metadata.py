import exifread


def extract_metadata(image_path):
    metadata = {
        "timestamp": None,
        "latitude": None,
        "longitude": None,
    }

    with open(image_path, "rb") as image:
        tags = exifread.process_file(image)

        if "EXIF DateTimeOriginal" in tags:
            metadata["timestamp"] = str(tags["EXIF DateTimeOriginal"])

        if "GPS GPSLatitude" in tags:
            metadata["latitude"] = str(tags["GPS GPSLatitude"])

        if "GPS GPSLongitude" in tags:
            metadata["longitude"] = str(tags["GPS GPSLongitude"])

    return metadata