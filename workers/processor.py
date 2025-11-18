from PIL import Image
from pathlib import Path
import shutil
import hashlib


def process_file(filepath: str, processed_dir: str) -> dict:
    """
    Example processing:
    - compute sha256
    - if image: create a thumbnail
    - if text: count words
    Returns a result dict to be stored in MongoDB.
    """
    fp = Path(filepath)
    result = {}


    # compute sha256
    with fp.open('rb') as f:
        data = f.read()
        result['sha256'] = hashlib.sha256(data).hexdigest()
    # handle image
    try:
        img = Image.open(fp)
        img.thumbnail((256, 256))
        thumb_path = Path(processed_dir) / f"thumb_{fp.name}"
        img.save(thumb_path)
        result['thumbnail'] = str(thumb_path)
        result['type'] = 'image'
    except Exception:
    # not an image, try text
        try:
            text = data.decode('utf-8', errors='ignore')
            words = len(text.split())
            result['word_count'] = words
            result['type'] = 'text'
        except Exception:
            result['type'] = 'binary'

    # move original file to processed_dir for archival
    archived = Path(processed_dir) / fp.name
    shutil.move(str(fp), archived)
    result['archived_path'] = str(archived)

    return result