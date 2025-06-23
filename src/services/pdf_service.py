"""
Serviço de PDF
============

Este módulo contém o serviço para manipulação de arquivos PDF.
"""

import fitz  # PyMuPDF
import os
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from PIL import Image
import io
import tempfile

from ..config.constants import PDF_CONFIG
from ..utils.logger import get_logger

logger = get_logger(__name__)

class PDFService:
    """Serviço para manipulação de arquivos PDF."""
    
    def __init__(self):
        """Inicializa o serviço PDF."""
        self.current_pdf = None
        self.current_page = 0
        self.total_pages = 0
        
    def initialize(self) -> bool:
        """Inicializa o serviço PDF."""
        try:
            logger.info("Inicializando serviço PDF")
            return True
        except Exception as e:
            logger.error(f"Erro ao inicializar serviço PDF: {str(e)}")
            return False
            
    def finalize(self) -> bool:
        """Finaliza o serviço PDF."""
        try:
            if self.current_pdf:
                self.current_pdf.close()
                self.current_pdf = None
            logger.info("Serviço PDF finalizado")
            return True
        except Exception as e:
            logger.error(f"Erro ao finalizar serviço PDF: {str(e)}")
            return False
    
    def open_pdf(self, pdf_path: str) -> bool:
        """Abre um arquivo PDF."""
        try:
            if not os.path.exists(pdf_path):
                logger.error(f"Arquivo PDF não encontrado: {pdf_path}")
                return False
                
            # Fecha PDF anterior se existir
            if self.current_pdf:
                self.current_pdf.close()
                
            # Abre novo PDF
            self.current_pdf = fitz.open(pdf_path)
            self.total_pages = len(self.current_pdf)
            self.current_page = 0
            
            logger.info(f"PDF aberto: {pdf_path} ({self.total_pages} páginas)")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao abrir PDF: {str(e)}")
            return False
    
    def close_pdf(self) -> bool:
        """Fecha o PDF atual."""
        try:
            if self.current_pdf:
                self.current_pdf.close()
                self.current_pdf = None
                self.total_pages = 0
                self.current_page = 0
            return True
        except Exception as e:
            logger.error(f"Erro ao fechar PDF: {str(e)}")
            return False
    
    def get_page_count(self) -> int:
        """Retorna o número total de páginas."""
        return self.total_pages
    
    def get_current_page(self) -> int:
        """Retorna a página atual."""
        return self.current_page
    
    def go_to_page(self, page_number: int) -> bool:
        """Vai para uma página específica."""
        try:
            if not self.current_pdf:
                return False
                
            if 0 <= page_number < self.total_pages:
                self.current_page = page_number
                return True
            else:
                logger.warning(f"Página {page_number} fora do intervalo (0-{self.total_pages-1})")
                return False
                
        except Exception as e:
            logger.error(f"Erro ao ir para página: {str(e)}")
            return False
    
    def next_page(self) -> bool:
        """Vai para a próxima página."""
        return self.go_to_page(self.current_page + 1)
    
    def previous_page(self) -> bool:
        """Vai para a página anterior."""
        return self.go_to_page(self.current_page - 1)
    
    def get_page_image(self, page_number: int = None, dpi: int = None) -> Optional[Image.Image]:
        """Converte uma página do PDF em imagem."""
        try:
            if not self.current_pdf:
                return None
                
            page_num = page_number if page_number is not None else self.current_page
            if not (0 <= page_num < self.total_pages):
                return None
                
            # Obtém a página
            page = self.current_pdf[page_num]
            
            # Define a resolução
            zoom = (dpi or PDF_CONFIG['dpi']) / 72.0
            mat = fitz.Matrix(zoom, zoom)
            
            # Renderiza a página
            pix = page.get_pixmap(matrix=mat)
            
            # Converte para PIL Image
            img_data = pix.tobytes("png")
            image = Image.open(io.BytesIO(img_data))
            
            return image
            
        except Exception as e:
            logger.error(f"Erro ao converter página para imagem: {str(e)}")
            return None
    
    def extract_text_from_page(self, page_number: int = None) -> str:
        """Extrai texto de uma página específica."""
        try:
            if not self.current_pdf:
                return ""
                
            page_num = page_number if page_number is not None else self.current_page
            if not (0 <= page_num < self.total_pages):
                return ""
                
            # Obtém a página
            page = self.current_pdf[page_num]
            
            # Extrai texto
            text = page.get_text()
            
            return text
            
        except Exception as e:
            logger.error(f"Erro ao extrair texto da página: {str(e)}")
            return ""
    
    def extract_text_from_all_pages(self) -> List[str]:
        """Extrai texto de todas as páginas."""
        try:
            if not self.current_pdf:
                return []
                
            texts = []
            for page_num in range(self.total_pages):
                text = self.extract_text_from_page(page_num)
                texts.append(text)
                
            return texts
            
        except Exception as e:
            logger.error(f"Erro ao extrair texto de todas as páginas: {str(e)}")
            return []
    
    def get_page_info(self, page_number: int = None) -> Dict[str, Any]:
        """Obtém informações de uma página."""
        try:
            if not self.current_pdf:
                return {}
                
            page_num = page_number if page_number is not None else self.current_page
            if not (0 <= page_num < self.total_pages):
                return {}
                
            # Obtém a página
            page = self.current_pdf[page_num]
            
            # Obtém informações
            rect = page.rect
            info = {
                'page_number': page_num + 1,
                'width': rect.width,
                'height': rect.height,
                'rotation': page.rotation,
                'has_text': page.get_text().strip() != "",
                'has_images': len(page.get_images()) > 0
            }
            
            return info
            
        except Exception as e:
            logger.error(f"Erro ao obter informações da página: {str(e)}")
            return {}
    
    def search_text(self, search_term: str, case_sensitive: bool = False) -> List[Dict[str, Any]]:
        """Busca texto no PDF."""
        try:
            if not self.current_pdf:
                return []
                
            results = []
            
            for page_num in range(self.total_pages):
                page = self.current_pdf[page_num]
                
                # Busca na página
                text_instances = page.search_for(
                    search_term, 
                    flags=0 if case_sensitive else fitz.TEXTFLAGS_CASE_INSENSITIVE
                )
                
                for inst in text_instances:
                    results.append({
                        'page': page_num + 1,
                        'rect': inst,
                        'text': search_term
                    })
                    
            return results
            
        except Exception as e:
            logger.error(f"Erro na busca de texto: {str(e)}")
            return []
    
    def extract_images_from_page(self, page_number: int = None) -> List[Image.Image]:
        """Extrai imagens de uma página."""
        try:
            if not self.current_pdf:
                return []
                
            page_num = page_number if page_number is not None else self.current_page
            if not (0 <= page_num < self.total_pages):
                return []
                
            # Obtém a página
            page = self.current_pdf[page_num]
            
            # Obtém imagens
            image_list = page.get_images()
            images = []
            
            for img_index, img in enumerate(image_list):
                try:
                    # Obtém a imagem
                    xref = img[0]
                    base_image = self.current_pdf.extract_image(xref)
                    image_bytes = base_image["image"]
                    
                    # Converte para PIL Image
                    image = Image.open(io.BytesIO(image_bytes))
                    images.append(image)
                    
                except Exception as e:
                    logger.warning(f"Erro ao extrair imagem {img_index}: {str(e)}")
                    continue
                    
            return images
            
        except Exception as e:
            logger.error(f"Erro ao extrair imagens da página: {str(e)}")
            return []
    
    def save_page_as_image(self, page_number: int = None, output_path: str = None, 
                          dpi: int = None, format: str = None) -> bool:
        """Salva uma página como imagem."""
        try:
            image = self.get_page_image(page_number, dpi)
            if not image:
                return False
                
            # Define formato padrão
            if not format:
                format = PDF_CONFIG['format']
                
            # Define caminho padrão se não fornecido
            if not output_path:
                page_num = page_number if page_number is not None else self.current_page
                with tempfile.NamedTemporaryFile(suffix=f'.{format.lower()}', delete=False) as tmp:
                    output_path = tmp.name
                    
            # Salva a imagem
            image.save(output_path, format=format)
            
            logger.info(f"Página salva como imagem: {output_path}")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao salvar página como imagem: {str(e)}")
            return False
    
    def get_pdf_info(self) -> Dict[str, Any]:
        """Obtém informações gerais do PDF."""
        try:
            if not self.current_pdf:
                return {}
                
            metadata = self.current_pdf.metadata
            
            info = {
                'page_count': self.total_pages,
                'title': metadata.get('title', ''),
                'author': metadata.get('author', ''),
                'subject': metadata.get('subject', ''),
                'creator': metadata.get('creator', ''),
                'producer': metadata.get('producer', ''),
                'creation_date': metadata.get('creationDate', ''),
                'modification_date': metadata.get('modDate', ''),
                'file_size': os.path.getsize(self.current_pdf.name) if self.current_pdf.name else 0
            }
            
            return info
            
        except Exception as e:
            logger.error(f"Erro ao obter informações do PDF: {str(e)}")
            return {}
    
    def is_pdf_valid(self, pdf_path: str) -> bool:
        """Verifica se um arquivo PDF é válido."""
        try:
            if not os.path.exists(pdf_path):
                return False
                
            # Tenta abrir o PDF
            doc = fitz.open(pdf_path)
            doc.close()
            return True
            
        except Exception as e:
            logger.error(f"PDF inválido: {str(e)}")
            return False
    
    def get_pdf_preview(self, pdf_path: str, page_number: int = 0, 
                       max_size: Tuple[int, int] = (300, 400)) -> Optional[Image.Image]:
        """Gera uma prévia do PDF."""
        try:
            if not self.is_pdf_valid(pdf_path):
                return None
                
            # Abre o PDF temporariamente
            doc = fitz.open(pdf_path)
            
            if page_number >= len(doc):
                page_number = 0
                
            # Obtém a página
            page = doc[page_number]
            
            # Calcula zoom para caber no tamanho máximo
            rect = page.rect
            zoom_x = max_size[0] / rect.width
            zoom_y = max_size[1] / rect.height
            zoom = min(zoom_x, zoom_y)
            
            # Renderiza a página
            mat = fitz.Matrix(zoom, zoom)
            pix = page.get_pixmap(matrix=mat)
            
            # Converte para PIL Image
            img_data = pix.tobytes("png")
            image = Image.open(io.BytesIO(img_data))
            
            doc.close()
            return image
            
        except Exception as e:
            logger.error(f"Erro ao gerar prévia do PDF: {str(e)}")
            return None 