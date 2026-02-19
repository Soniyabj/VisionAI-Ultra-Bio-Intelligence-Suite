import face_recognition
import pickle
import os
import logging
import cv2
import numpy as np
from PIL import Image
from utils.dataset_loader import load_dataset

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def generate_encodings(dataset_path, encoding_file="encodings.p"):
    """
    Loads images from the dataset, encodes faces, and saves them to a pickle file.
    """
    logger.info("Starting face encoding process...")
    
    try:
        image_paths, names = load_dataset(dataset_path)
    except Exception as e:
        logger.error(f"Failed to load dataset: {e}")
        return

    encode_list_known = []
    final_names = []
    
    for path, name in zip(image_paths, names):
        try:
            # Load with PIL for standard RGB handling
            pil_img = Image.open(path).convert('RGB')
            img = np.array(pil_img, dtype=np.uint8)
            
            # Standardize resolution for stability
            w, h = img.shape[1], img.shape[0]
            if w > 1000:
                img = cv2.resize(img, (800, int(h * 800 / w)))
            
            # Final conversion to ensure C-contiguous uint8 array
            img = np.ascontiguousarray(img)
            
            logger.info(f"Encoding {name}: Shape={img.shape}, Type={img.dtype}")
            
            # Detect faces
            face_locs = face_recognition.face_locations(img)
            if not face_locs:
                logger.warning(f"No face detected in {name}")
                continue
                
            encodings = face_recognition.face_encodings(img, face_locs)
            
            if len(encodings) > 0:
                encode_list_known.append(encodings[0])
                final_names.append(name.strip())
                logger.info(f"Successfully encoded: {name}")
            else:
                logger.warning(f"Failed to create encoding for {name}")

        except Exception as e:
            logger.error(f"Error on {name}: {e}")

    # Combine encodings with names
    data = {"encodings": encode_list_known, "names": final_names}
    
    try:
        with open(encoding_file, "wb") as f:
            pickle.dump(data, f)
        logger.info(f"Saved {len(encode_list_known)} encodings to {encoding_file}")
    except Exception as e:
        logger.error(f"Failed to save {encoding_file}: {e}")

if __name__ == "__main__":
    generate_encodings("dataset")
