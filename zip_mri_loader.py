
import io
import zipfile
import numpy as np
from PIL import Image

MODALITIES = {
    "T1c": ["t1c"],
    "T1n": ["t1n"],
    "T2f": ["t2f", "flair"],
    "T2w": ["t2w"]
}

def load_mri_from_zip(uploaded_zip):
    """
    Load four MRI modalities from a ZIP file.

    Returns:
        MRI array with shape (128, 128, 4), float32.
    """

    try:
        zip_bytes = uploaded_zip.getvalue()
        
        with zipfile.ZipFile(io.BytesIO(zip_bytes)) as archive:
            image_files = [
                name for name in archive.namelist()
                if not name.endswith("/")
                and name.lower().endswith((".png", ".jpg", ".jpeg"))
            ]

            selected = {}

            for modality, keywords in MODALITIES.items():
                matches = [
                    name for name in image_files
                    if any(
                        keyword in name.split("/")[-1].lower()
                        for keyword in keywords
                    )
                ]

                if len(matches) != 1:
                    raise ValueError(
                        f"Expected exactly one {modality} image, "
                        f"but found {len(matches)}."
                    )

                selected[modality] = matches[0]

            channels = []

            for modality in ["T1c", "T1n", "T2f", "T2w"]:
                image_bytes = archive.read(selected[modality])

                image = Image.open(
                    io.BytesIO(image_bytes)
                ).convert("L")

                image = image.resize(
                    (128, 128),
                    Image.Resampling.BILINEAR
                )

                array = np.asarray(
                    image,
                    dtype=np.float32
                ) / 255.0

                channels.append(array)

            mri_array = np.stack(channels, axis=-1)

            if mri_array.shape != (128, 128, 4):
                raise ValueError("Invalid MRI input dimensions.")

            if not np.isfinite(mri_array).all():
                raise ValueError("MRI contains invalid values.")

            return mri_array

    except zipfile.BadZipFile:
        raise ValueError("The uploaded file is not a valid ZIP archive.")
