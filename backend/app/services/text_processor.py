"""
Text-processing services
"""

from typing import List, Optional
from ..utils.file_parser import FileParser, split_text_into_chunks


class TextProcessor:
    """Text Processor"""
    
    @staticmethod
    def extract_from_files(file_paths: List[str]) -> str:
        """Extract text from multiple files"""
        return FileParser.extract_from_multiple(file_paths)
    
    @staticmethod
    def split_text(
        text: str,
        chunk_size: int = 500,
        overlap: int = 50
    ) -> List[str]:
        """
        Split Text
        
        Args:
            text: Original text
            chunk_size: Block Size
            overlap: Overlap Size
            
        Returns:
            Text Block List
        """
        return split_text_into_chunks(text, chunk_size, overlap)
    
    @staticmethod
    def preprocess_text(text: str) -> str:
        """
        Pre-processed text
        - Remove Additional Space
        - Standardized line break
        
        Args:
            text: Original text
            
        Returns:
            Processed text
        """
        import re
        
        # Standardized line break
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        
        # Remove continuous empty lines (retain a maximum of two lines)
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Remove a blank at the end of the line
        lines = [line.strip() for line in text.split('\n')]
        text = '\n'.join(lines)
        
        return text.strip()
    
    @staticmethod
    def get_text_stats(text: str) -> dict:
        """Access to text statistics"""
        return {
            "total_chars": len(text),
            "total_lines": text.count('\n') + 1,
            "total_words": len(text.split()),
        }

