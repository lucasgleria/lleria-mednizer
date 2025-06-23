from .ocr_service import OCRService
from .pdf_service import PDFService
from .image_service import ImageService
from src.utils.helpers import extract_medicine_name, extract_quantity_and_measure
from src.config.settings import OCR
import threading
import time

# Constantes locais baseadas nas configurações
OCR_TIMEOUT = OCR.get("timeout", 5)
OCR_CONFIDENCE_THRESHOLD = OCR.get("confidence_threshold_value", 0.7)

class ExtractionService:
    def __init__(self):
        self.ocr_service = OCRService()
        self.pdf_service = PDFService()
        self.image_service = ImageService()
        self._extraction_lock = threading.Lock()

    def extract_from_image(self, image_path, timeout=OCR_TIMEOUT):
        """Extrai informações de uma imagem."""
        try:
            # Carrega e pré-processa a imagem
            if not self.image_service.load_image(image_path):
                return None, None, None

            processed_image = self.image_service.preprocess_image()
            if processed_image is None:
                return None, None, None

            # Converte para PIL Image para OCR
            pil_image = self.image_service.convert_to_pil(processed_image)
            if pil_image is None:
                return None, None, None

            # Extrai texto usando OCR
            with self._extraction_lock:
                result = self.ocr_service.process_image(processed_image, timeout)

            if result is None:
                return None, None, None

            nome, quantidade, medida = result
            return nome, quantidade, medida

        except Exception as e:
            print(f"Erro ao extrair dados da imagem: {e}")
            return None, None, None

    def extract_from_pdf(self, pdf_path, page_number=0, timeout=OCR_TIMEOUT):
        """Extrai informações de uma página de PDF."""
        try:
            # Abre o PDF
            if not self.pdf_service.open_pdf(pdf_path):
                return None, None, None

            # Extrai texto da página
            text = self.pdf_service.extract_text(page_number)
            if text is None:
                return None, None, None

            # Tenta extrair informações do texto
            nome = extract_medicine_name(text)
            quantidade, medida = extract_quantity_and_measure(text)

            # Se não encontrou no texto, tenta OCR na imagem da página
            if nome is None or quantidade is None:
                page_image = self.pdf_service.get_page_image(page_number)
                if page_image is not None:
                    # Converte para OpenCV
                    cv2_image = self.image_service.convert_to_cv2(page_image)
                    if cv2_image is not None:
                        # Processa a imagem
                        processed_image = self.image_service.preprocess_image(cv2_image)
                        if processed_image is not None:
                            with self._extraction_lock:
                                result = self.ocr_service.process_image(processed_image, timeout)
                            if result is not None:
                                nome = nome or result[0]
                                if quantidade is None:
                                    quantidade = result[1]
                                if medida is None:
                                    medida = result[2]

            return nome, quantidade, medida

        except Exception as e:
            print(f"Erro ao extrair dados do PDF: {e}")
            return None, None, None
        finally:
            self.pdf_service.close_pdf()

    def extract_from_text(self, text):
        """Extrai informações de um texto."""
        try:
            nome = extract_medicine_name(text)
            quantidade, medida = extract_quantity_and_measure(text)
            return nome, quantidade, medida
        except Exception as e:
            print(f"Erro ao extrair dados do texto: {e}")
            return None, None, None

    def validate_extraction(self, nome, quantidade, medida):
        """Valida os dados extraídos."""
        if nome is None:
            return False, "Nome do medicamento não encontrado"
        
        if quantidade is None:
            return False, "Quantidade não encontrada"
        
        if medida is None:
            return False, "Unidade de medida não encontrada"
        
        return True, "Dados extraídos com sucesso"

    def extract_with_retry(self, source_path, max_retries=3, timeout=OCR_TIMEOUT):
        """Tenta extrair dados com múltiplas tentativas."""
        for attempt in range(max_retries):
            try:
                # Determina o tipo de arquivo
                if source_path.lower().endswith('.pdf'):
                    nome, quantidade, medida = self.extract_from_pdf(source_path, timeout=timeout)
                else:
                    nome, quantidade, medida = self.extract_from_image(source_path, timeout=timeout)

                # Valida os resultados
                is_valid, message = self.validate_extraction(nome, quantidade, medida)
                if is_valid:
                    return nome, quantidade, medida

                print(f"Tentativa {attempt + 1} falhou: {message}")
                time.sleep(1)  # Espera um pouco antes da próxima tentativa

            except Exception as e:
                print(f"Erro na tentativa {attempt + 1}: {e}")
                time.sleep(1)

        return None, None, None 