import os
import cv2
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/system.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def load_dataset(dataset_path):
    """
    Scans the dataset folder and returns a list of image paths and their corresponding names.
    Expected format: Name.jpg or Name.png
    """
    if not os.path.exists(dataset_path):
        logger.error(f"Dataset path '{dataset_path}' does not exist.")
        raise FileNotFoundError(f"Dataset path '{dataset_path}' not found.")

    image_paths = []
    names = []

    for file in os.listdir(dataset_path):
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            path = os.path.join(dataset_path, file)
            name = os.path.splitext(file)[0]
            image_paths.append(path)
            names.append(name)
            logger.info(f"Found image for: {name}")

    if not image_paths:
        logger.warning(f"No valid images found in '{dataset_path}'.")
    
    return image_paths, names

if __name__ == "__main__":
    # Test loading
    try:
        paths, names = load_dataset("dataset")
        print(f"Loaded {len(names)} students: {names}")
    except Exception as e:
        print(f"Error: {e}")
