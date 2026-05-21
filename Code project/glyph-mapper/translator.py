"""
Glyph-Mapper Protocol: Translation Engine
==========================================

This module contains the core translation logic.
- Encoding: Converts English text to Glyph text
- Decoding: Converts Glyph text back to English
- Input validation and error handling
- O(n) time complexity for all operations
"""

from glyph_map import GLYPH_MAP, REVERSE_GLYPH_MAP, is_valid_character
from typing import Tuple, List


class GlyphTranslator:
    """
    Main translator class for encoding/decoding text using the Glyph-Mapper Protocol.
    """
    
    def __init__(self):
        """Initialize the translator with the glyph map."""
        self.glyph_map = GLYPH_MAP
        self.reverse_map = REVERSE_GLYPH_MAP
        self.stats = {
            'total_chars': 0,
            'mapped_chars': 0,
            'unmapped_chars': 0,
        }
    
    def encode(self, text: str, strict_mode: bool = False) -> Tuple[str, dict]:
        """
        Encode English text to Glyph text.
        
        Time Complexity: O(n) where n is the length of the input text
        
        Args:
            text: The English text to encode
            strict_mode: If True, fail on unmapped characters. If False, skip them.
        
        Returns:
            A tuple of (encoded_text, statistics)
            
        Raises:
            ValueError: If strict_mode=True and unmapped characters are found
        """
        if not text:
            return "", self._get_stats()
        
        encoded = []
        stats = {
            'total_chars': len(text),
            'mapped_chars': 0,
            'unmapped_chars': 0,
            'unmapped_list': []
        }
        
        # O(n) iteration through input
        for char in text:
            if char in self.glyph_map:
                encoded.append(self.glyph_map[char])
                stats['mapped_chars'] += 1
            else:
                if strict_mode:
                    raise ValueError(f"Unmapped character in strict mode: '{char}'")
                else:
                    # Skip unmapped characters but track them
                    stats['unmapped_chars'] += 1
                    if char not in stats['unmapped_list']:
                        stats['unmapped_list'].append(char)
        
        return ''.join(encoded), stats
    
    def encode_with_skip_unmapped(self, text: str, skip_char: str = '⊘') -> Tuple[str, dict]:
        """
        Encode text, replacing unmapped characters with a placeholder.
        
        Time Complexity: O(n)
        
        Args:
            text: The English text to encode
            skip_char: Character to use for unmapped chars (default: ⊘)
        
        Returns:
            A tuple of (encoded_text, statistics)
        """
        if not text:
            return "", self._get_stats()
        
        encoded = []
        stats = {
            'total_chars': len(text),
            'mapped_chars': 0,
            'unmapped_chars': 0,
            'unmapped_list': []
        }
        
        for char in text:
            if char in self.glyph_map:
                encoded.append(self.glyph_map[char])
                stats['mapped_chars'] += 1
            else:
                encoded.append(skip_char)
                stats['unmapped_chars'] += 1
                if char not in stats['unmapped_list']:
                    stats['unmapped_list'].append(char)
        
        return ''.join(encoded), stats
    
    def decode(self, glyph_text: str, strict_mode: bool = False) -> Tuple[str, dict]:
        """
        Decode Glyph text back to English text.
        
        Time Complexity: O(n)
        
        Args:
            glyph_text: The glyph-encoded text
            strict_mode: If True, fail on unrecognized glyphs
        
        Returns:
            A tuple of (decoded_text, statistics)
            
        Raises:
            ValueError: If strict_mode=True and unrecognized glyphs are found
        """
        if not glyph_text:
            return "", self._get_stats()
        
        decoded = []
        stats = {
            'total_chars': len(glyph_text),
            'mapped_chars': 0,
            'unmapped_chars': 0,
            'unmapped_list': []
        }
        
        for char in glyph_text:
            if char in self.reverse_map:
                decoded.append(self.reverse_map[char])
                stats['mapped_chars'] += 1
            elif char == ' ':
                # Space is preserved in both encoding and decoding
                decoded.append(' ')
                stats['mapped_chars'] += 1
            else:
                if strict_mode:
                    raise ValueError(f"Unrecognized glyph in strict mode: '{char}'")
                else:
                    stats['unmapped_chars'] += 1
                    if char not in stats['unmapped_list']:
                        stats['unmapped_list'].append(char)
        
        return ''.join(decoded), stats
    
    def validate_text(self, text: str) -> dict:
        """
        Validate if text can be fully encoded.
        
        Time Complexity: O(n)
        
        Args:
            text: The text to validate
        
        Returns:
            A dictionary with validation results
        """
        unmapped = []
        mapped_count = 0
        
        for char in text:
            if char not in self.glyph_map:
                if char not in unmapped:
                    unmapped.append(char)
            else:
                mapped_count += 1
        
        return {
            'is_valid': len(unmapped) == 0,
            'mapped_count': mapped_count,
            'unmapped_count': len(unmapped),
            'unmapped_chars': unmapped,
            'coverage': f"{(mapped_count / len(text) * 100):.1f}%" if text else "0%"
        }
    
    def get_character_distribution(self, text: str) -> dict:
        """
        Get character distribution statistics for the text.
        
        Time Complexity: O(n)
        
        Args:
            text: The text to analyze
        
        Returns:
            Dictionary with distribution stats
        """
        dist = {}
        for char in text:
            if char in self.glyph_map:
                dist[char] = dist.get(char, 0) + 1
        
        # Sort by frequency
        sorted_dist = dict(sorted(dist.items(), key=lambda x: x[1], reverse=True))
        return sorted_dist
    
    def _get_stats(self) -> dict:
        """Get blank stats."""
        return {
            'total_chars': 0,
            'mapped_chars': 0,
            'unmapped_chars': 0,
        }


# ============================================================================
# DEMONSTRATION FUNCTIONS
# ============================================================================

def demonstrate_encoding():
    """Show encoding examples."""
    translator = GlyphTranslator()
    
    test_phrases = [
        "Hello, World!",
        "The quick brown fox jumps over the lazy dog.",
        "Python is awesome!",
        "I have 5 apples.",
    ]
    
    print("\n" + "="*80)
    print("ENCODING DEMONSTRATION")
    print("="*80)
    
    for phrase in test_phrases:
        encoded, stats = translator.encode(phrase)
        print(f"\nOriginal:  {phrase}")
        print(f"Encoded:   {encoded}")
        print(f"Stats:     Mapped={stats['mapped_chars']}, Unmapped={stats['unmapped_chars']}")
        if stats['unmapped_list']:
            print(f"Unmapped:  {stats['unmapped_list']}")


def demonstrate_decoding():
    """Show decoding examples."""
    translator = GlyphTranslator()
    
    # First encode something
    original = "Hello, World!"
    encoded, _ = translator.encode(original)
    decoded, stats = translator.decode(encoded)
    
    print("\n" + "="*80)
    print("DECODING DEMONSTRATION")
    print("="*80)
    print(f"\nOriginal:  {original}")
    print(f"Encoded:   {encoded}")
    print(f"Decoded:   {decoded}")
    print(f"Match:     {'✓ YES' if original == decoded else '✗ NO'}")


if __name__ == "__main__":
    demonstrate_encoding()
    demonstrate_decoding()
