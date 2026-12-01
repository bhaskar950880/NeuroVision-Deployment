
import numpy as np
import tensorflow as tf
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_DIR / "best_age_aware_unet.keras"

# Age normalization values used during model training
AGE_MEAN = 9.44877
AGE_STD = 4.774816


@tf.keras.utils.register_keras_serializable()
def load_age_aware_model():
    return tf.keras.models.load_model(
        MODEL_PATH,
        compile=False
    )


def predict_mri(model, mri_array, age_years):
    """
    Predict segmentation for one prepared 4-channel MRI.

    Expected MRI shape: (128, 128, 4)
    Expected age: years
    """

    mri_array = np.asarray(mri_array, dtype=np.float32)

    if mri_array.shape != (128, 128, 4):
        raise ValueError(
            f"Expected MRI shape (128, 128, 4), "
            f"but received {mri_array.shape}"
        )

    if not np.isfinite(mri_array).all():
        raise ValueError("MRI contains invalid values.")

    if not np.isfinite(age_years) or age_years < 0 or age_years > 120:
        raise ValueError("Age must be between 0 and 120 years.")

    # Add batch dimension
    mri_batch = np.expand_dims(mri_array, axis=0)

    # Normalize age exactly as during training
    normalized_age = np.array(
        [[(float(age_years) - AGE_MEAN) / AGE_STD]],
        dtype=np.float32
    )

    # Model inference
    probabilities = model.predict(
        [mri_batch, normalized_age],
        verbose=0
    )

    # Convert class probabilities to segmentation labels
    predicted_mask = np.argmax(
        probabilities[0],
        axis=-1
    ).astype(np.uint8)

    return {
        "mask": predicted_mask,
        "probabilities": probabilities[0],
        "tumour_pixels": int(np.sum(predicted_mask > 0)),
        "predicted_classes": np.unique(predicted_mask).tolist()
    }


def generate_gradcam(model, mri_array, age_years):
    """
    Generate a Grad-CAM heatmap for the predicted tumour region.
    Expected MRI shape: (128, 128, 4)
    """

    mri_array = np.asarray(mri_array, dtype=np.float32)

    if mri_array.shape != (128, 128, 4):
        raise ValueError(
            f"Expected MRI shape (128, 128, 4), "
            f"but received {mri_array.shape}"
        )

    if not np.isfinite(mri_array).all():
        raise ValueError("MRI contains invalid values.")

    normalized_age = np.array(
        [[(float(age_years) - AGE_MEAN) / AGE_STD]],
        dtype=np.float32
    )

    mri_batch = np.expand_dims(mri_array, axis=0)

    last_conv_layer = model.get_layer("conv2d_14")

    grad_model = tf.keras.models.Model(
        inputs=model.inputs,
        outputs=[last_conv_layer.output, model.output]
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(
            [mri_batch, normalized_age],
            training=False
        )

        predicted_classes = tf.argmax(
            predictions[0],
            axis=-1
        )

        tumour_region = tf.cast(
            predicted_classes > 0,
            tf.float32
        )

        tumour_probability = tf.reduce_max(
            predictions[0, :, :, 1:],
            axis=-1
        )

        target_score = tf.reduce_sum(
            tumour_probability * tumour_region
        )

    grads = tape.gradient(target_score, conv_outputs)

    if grads is None:
        raise ValueError(
            "Grad-CAM gradients could not be calculated."
        )

    pooled_grads = tf.reduce_mean(
        grads,
        axis=(1, 2)
    )

    conv_outputs = conv_outputs[0]
    pooled_grads = pooled_grads[0]

    heatmap = tf.reduce_sum(
        conv_outputs * pooled_grads,
        axis=-1
    )

    heatmap = tf.nn.relu(heatmap)
    heatmap = heatmap.numpy()

    if heatmap.max() > 0:
        heatmap = heatmap / heatmap.max()

    return heatmap
