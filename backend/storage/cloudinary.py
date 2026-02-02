import cloudinary
from backend.schemas.transformations import Transformations


def build_transform_url(storage_path: str, transformations: Transformations):
    t = []

    if transformations.resize:
        t.append(
            {
                "width": transformations.resize.width,
                "height": transformations.resize.height,
                "crop": "fill",
            }
        )

    if transformations.rotate:
        t.append({"angle": transformations.rotate})

    if transformations.filters:
        if transformations.filters.grayscale:
            t.append({"effect": "grayscale"})
        if transformations.filters.sepia:
            t.append({"effect": "sepia"})

    parts = storage_path.split("/upload/")
    if len(parts) != 2:
        return storage_path
    path_with_version = parts[1]
    public_id = "/".join(path_with_version.split("/")[1:]).rsplit(".", 1)[0]

    return cloudinary.CloudinaryImage(public_id).build_url(transformation=t)
