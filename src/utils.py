import hashlib
import os
from PIL import Image
from typing import Tuple


def generate_salt() -> bytes:
    return os.urandom(32)


def hash_password(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000, dklen=64)


def verify_password(password: str, salt: bytes, password_hash: bytes) -> bool:
    computed_hash = hash_password(password, salt)
    return computed_hash == password_hash


def resize_image(input_path: str, output_path: str, size: Tuple[int, int] = (300, 200)) -> bool:
    try:
        with Image.open(input_path) as img:
            if img.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            
            img.thumbnail(size, Image.Resampling.LANCZOS)
            
            new_img = Image.new('RGB', size, (255, 255, 255))
            
            x = (size[0] - img.width) // 2
            y = (size[1] - img.height) // 2
            new_img.paste(img, (x, y))
            
            new_img.save(output_path, 'JPEG', quality=85)
            return True
    except Exception as e:
        print(f"Ошибка обработки изображения: {e}")
        return False