import cv2
import numpy as np
from PIL import Image
import os
from pathlib import Path
from ..config.settings import IMAGES_DIR
from ..utils.helpers import create_unique_filename, is_valid_image

class ImageService:
    def __init__(self):
        self.current_image = None
        self.current_path = None

    def load_image(self, image_path):
        """Carrega uma imagem do disco."""
        if not is_valid_image(image_path):
            raise ValueError("Arquivo de imagem inválido")

        try:
            self.current_image = cv2.imread(image_path)
            if self.current_image is None:
                raise ValueError(f"Não foi possível carregar a imagem: {image_path}")
            
            self.current_path = image_path
            return True
        except Exception as e:
            print(f"Erro ao carregar imagem: {e}")
            return False

    def save_image(self, image=None, filename=None):
        """Salva uma imagem no disco."""
        try:
            if image is None:
                image = self.current_image
            if image is None:
                raise ValueError("Nenhuma imagem para salvar")

            if filename is None:
                filename = create_unique_filename(IMAGES_DIR, "image.png")
            else:
                filename = os.path.join(IMAGES_DIR, filename)

            cv2.imwrite(filename, image)
            return filename
        except Exception as e:
            print(f"Erro ao salvar imagem: {e}")
            return None

    def preprocess_image(self, image=None):
        """Pré-processa a imagem para melhorar resultados de OCR."""
        try:
            if image is None:
                image = self.current_image
            if image is None:
                raise ValueError("Nenhuma imagem para processar")

            # Converte para escala de cinza
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Aplica threshold adaptativo
            thresh = cv2.adaptiveThreshold(
                gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                cv2.THRESH_BINARY, 11, 2
            )
            
            # Remove ruído
            denoised = cv2.fastNlMeansDenoising(thresh)
            
            # Melhora contraste
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
            enhanced = clahe.apply(gray)
            
            return enhanced
        except Exception as e:
            print(f"Erro ao pré-processar imagem: {e}")
            return None

    def resize_image(self, image=None, max_size=(800, 800)):
        """Redimensiona a imagem mantendo a proporção."""
        try:
            if image is None:
                image = self.current_image
            if image is None:
                raise ValueError("Nenhuma imagem para redimensionar")

            height, width = image.shape[:2]
            
            # Calcula a proporção
            ratio = min(max_size[0]/width, max_size[1]/height)
            new_size = (int(width*ratio), int(height*ratio))
            
            # Redimensiona
            resized = cv2.resize(image, new_size, interpolation=cv2.INTER_AREA)
            
            return resized
        except Exception as e:
            print(f"Erro ao redimensionar imagem: {e}")
            return None

    def rotate_image(self, image=None, angle=0):
        """Rotaciona a imagem."""
        try:
            if image is None:
                image = self.current_image
            if image is None:
                raise ValueError("Nenhuma imagem para rotacionar")

            height, width = image.shape[:2]
            center = (width/2, height/2)
            
            # Matriz de rotação
            rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
            
            # Aplica rotação
            rotated = cv2.warpAffine(image, rotation_matrix, (width, height))
            
            return rotated
        except Exception as e:
            print(f"Erro ao rotacionar imagem: {e}")
            return None

    def convert_to_pil(self, image=None):
        """Converte imagem OpenCV para PIL Image."""
        try:
            if image is None:
                image = self.current_image
            if image is None:
                raise ValueError("Nenhuma imagem para converter")

            # Converte de BGR para RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Converte para PIL Image
            pil_image = Image.fromarray(rgb_image)
            
            return pil_image
        except Exception as e:
            print(f"Erro ao converter imagem: {e}")
            return None

    def convert_to_cv2(self, pil_image):
        """Converte PIL Image para OpenCV."""
        try:
            # Converte para array numpy
            np_image = np.array(pil_image)
            
            # Converte de RGB para BGR
            cv2_image = cv2.cvtColor(np_image, cv2.COLOR_RGB2BGR)
            
            return cv2_image
        except Exception as e:
            print(f"Erro ao converter imagem: {e}")
            return None

    def get_image_info(self, image=None):
        """Retorna informações sobre a imagem."""
        try:
            if image is None:
                image = self.current_image
            if image is None:
                raise ValueError("Nenhuma imagem para analisar")

            height, width = image.shape[:2]
            channels = 1 if len(image.shape) == 2 else image.shape[2]
            
            return {
                'width': width,
                'height': height,
                'channels': channels,
                'dtype': str(image.dtype)
            }
        except Exception as e:
            print(f"Erro ao obter informações da imagem: {e}")
            return None

    def apply_filters(self, image=None, filters=None):
        """Aplica filtros à imagem."""
        try:
            if image is None:
                image = self.current_image
            if image is None:
                raise ValueError("Nenhuma imagem para filtrar")

            if filters is None:
                filters = ['blur', 'sharpen']

            result = image.copy()
            
            for filter_name in filters:
                if filter_name == 'blur':
                    result = cv2.GaussianBlur(result, (5, 5), 0)
                elif filter_name == 'sharpen':
                    kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
                    result = cv2.filter2D(result, -1, kernel)
                elif filter_name == 'grayscale':
                    result = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)
                    result = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)
            
            return result
        except Exception as e:
            print(f"Erro ao aplicar filtros: {e}")
            return None 