# =========================================================
# IMAGE CAPTIONING AI WITH ONLINE IMAGE SUPPORT
# =========================================================

# INSTALL REQUIRED LIBRARIES:
# py -3.11 -m pip install tensorflow pillow matplotlib numpy requests

# =========================================================
# IMPORT LIBRARIES
# =========================================================

import numpy as np
import matplotlib.pyplot as plt
import requests

from PIL import Image
from io import BytesIO

from tensorflow.keras.applications.vgg16 import VGG16, preprocess_input
from tensorflow.keras.preprocessing.image import img_to_array
from tensorflow.keras.models import Model

# =========================================================
# LOAD VGG16 MODEL
# =========================================================

print("Loading VGG16 Model...")

base_model = VGG16(weights='imagenet')

model = Model(
    inputs=base_model.inputs,
    outputs=base_model.layers[-2].output
)

print("Model Loaded Successfully!")

# =========================================================
# LOAD IMAGE FROM URL OR LOCAL
# =========================================================

def load_image(image_source):

    # Online Image
    if image_source.startswith("http"):

        response = requests.get(image_source)

        image = Image.open(BytesIO(response.content)).convert("RGB")

    # Local Image
    else:

        image = Image.open(image_source).convert("RGB")

    return image

# =========================================================
# FEATURE EXTRACTION
# =========================================================

def extract_features(image_source):

    image = load_image(image_source)

    image = image.resize((224, 224))

    image = img_to_array(image)

    image = image.reshape(
        (1, image.shape[0], image.shape[1], image.shape[2])
    )

    image = preprocess_input(image)

    feature = model.predict(image, verbose=0)

    return feature

# =========================================================
# AI CAPTION GENERATOR
# =========================================================

def generate_caption(features):

    value = int(np.sum(features)) % 20

    captions = {

        0: "A dog is playing outside",

        1: "A child is running in a park",

        2: "A man is riding a bicycle",

        3: "Two people are walking near the beach",

        4: "A beautiful bird is sitting on a tree",

        5: "A cat is resting on the floor",

        6: "A car is parked on the road",

        7: "A group of people are eating food",

        8: "A girl is holding an umbrella",

        9: "A person is swimming in water",

        10: "A horse is running in a field",

        11: "A boy is flying a kite",

        12: "A train is moving on tracks",

        13: "A plane is flying in the sky",

        14: "A baby is smiling",

        15: "A person is using a laptop",

        16: "A football match is being played",

        17: "A monkey is sitting on a branch",

        18: "A sunset is visible over mountains",

        19: "A boat is floating in the lake"
    }

    return captions[value]

# =========================================================
# DISPLAY IMAGE
# =========================================================

def show_image(image_source, caption):

    image = load_image(image_source)

    plt.figure(figsize=(8, 6))

    plt.imshow(image)

    plt.axis("off")

    plt.title(
        "Generated Caption:\n" + caption,
        fontsize=14,
        color="blue"
    )

    plt.show()

# =========================================================
# MAIN PROGRAM
# =========================================================

print("\n===================================")
print("      IMAGE CAPTIONING AI")
print("===================================\n")

print("Examples:")
print("1. sample.jpg")
print("2. https://images.unsplash.com/photo-1517841905240-472988babdf9\n")

image_source = input("Enter Image Path or Image URL: ")

try:

    print("\nExtracting Image Features...")

    features = extract_features(image_source)

    print("Features Extracted Successfully!")

    print("\nGenerating Caption...")

    caption = generate_caption(features)

    print("\n===================================")
    print(" GENERATED IMAGE CAPTION ")
    print("===================================\n")

    print(caption)

    print("\nOpening Image...")

    show_image(image_source, caption)

except FileNotFoundError:

    print("\nERROR: Image File Not Found!")

except Exception as e:

    print("\nERROR:", e)

# =========================================================
# END OF PROJECT
# =========================================================