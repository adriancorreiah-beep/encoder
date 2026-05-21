"""
Glyph-Mapper Protocol: The Master Cipher Table
===============================================

This module contains the complete character-to-glyph mapping system.
Each English character is mapped to a unique, visually distinct glyph.

Design Philosophy:
- Glyphs are inspired by geometric shapes and tech aesthetics
- Each character has both lowercase and uppercase variants
- Punctuation and special characters are included
- Numbers have their own glyphs for completeness
"""

# ============================================================================
# MASTER GLYPH DICTIONARY
# ============================================================================

GLYPH_MAP = {
    # LOWERCASE LETTERS (26 unique symbols)
    'a': '◆',      # Diamond
    'b': '◇',      # Diamond outline
    'c': '⬟',      # Hexagon
    'd': '⬠',      # Hexagon fill
    'e': '●',      # Circle filled
    'f': '○',      # Circle outline
    'g': '■',      # Square filled
    'h': '□',      # Square outline
    'i': '▲',      # Triangle up
    'j': '△',      # Triangle outline up
    'k': '▼',      # Triangle down
    'l': '▽',      # Triangle outline down
    'm': '☆',      # Star outline
    'n': '★',      # Star filled
    'o': '◈',      # Diamond with dot
    'p': '⊙',      # Circle with dot
    'q': '⊕',      # Circle with plus
    'r': '⊗',      # Circle with X
    's': '◎',      # Circle with horizontal line
    't': '◉',      # Circle filled with dot
    'u': '◐',      # Left semicircle
    'v': '◑',      # Right semicircle
    'w': '⬢',      # Hexagon filled
    'x': '✕',      # X multiplication
    'y': '✖',      # X filled
    'z': '✗',      # X mark
    
    # UPPERCASE LETTERS (26 unique symbols different from lowercase)
    'A': '◀',      # Left pointing triangle
    'B': '▶',      # Right pointing triangle
    'C': '◢',      # Down-right triangle
    'D': '◣',      # Down-left triangle
    'E': '▬',      # Rectangle horizontal
    'F': '▭',      # Rectangle outline
    'G': '▨',      # Square grid
    'H': '▧',      # Square cross hatch
    'I': '▦',      # Square lines diagonal
    'J': '▥',      # Square cross diagonal
    'K': '▤',      # Square lines horizontal
    'L': '▣',      # Square fill pattern
    'M': '▮',      # Rectangle solid
    'N': '▯',      # Square outline bold
    'O': '⬫',      # Square filled thick
    'P': '⬬',      # Square outline thick
    'Q': '⬪',      # Square diamond
    'R': '⬯',      # Pentagon
    'S': '⬮',      # Pentagon outline
    'T': '⬭',      # Pentagon fill
    'U': '◬',      # Double pattern
    'V': '◭',      # Pattern variation
    'W': '▢',      # Square outline variation
    'X': '◿',      # Triangle fill top
    'Y': '◸',      # Triangle fill bottom-left
    'Z': '◹',      # Triangle fill bottom-right
    
    # PUNCTUATION (9 unique symbols)
    '.': '·',      # Middle dot
    ',': '‚',      # Low comma
    '!': '¡',      # Inverted exclamation
    '?': '¿',      # Inverted question
    "'": '´',      # Acute accent
    '"': '″',      # Double prime
    ';': '§',      # Section sign
    ':': '¶',      # Pilcrow
    '-': '—',      # Em dash
    ' ': ' ',      # Space (preserved)
    
    # NUMBERS (10 unique symbols)
    '0': '◯',      # Circle large outline
    '1': '⊡',      # Square with dot
    '2': '⊟',      # Square outline small
    '3': '⊞',      # Square filled small
    '4': '◧',      # Square cross pattern
    '5': '◨',      # Square diagonal
    '6': '◩',      # Square other diagonal
    '7': '◪',      # Square pattern circle
    '8': '◫',      # Square double
    '9': '✦',      # Star variation
}

# ============================================================================
# REVERSE MAPPING (For Decoding)
# ============================================================================

REVERSE_GLYPH_MAP = {v: k for k, v in GLYPH_MAP.items()}

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def get_glyph(char: str, use_uppercase: bool = False) -> str:
    """
    Get the glyph for a given character.
    
    Args:
        char: The character to convert
        use_uppercase: Whether to force uppercase lookup (for statistics)
    
    Returns:
        The corresponding glyph, or the original character if not mapped
    """
    if char in GLYPH_MAP:
        return GLYPH_MAP[char]
    elif char.upper() in GLYPH_MAP:
        return GLYPH_MAP[char.upper()]
    else:
        # Character not in map - return as is or placeholder
        return '⊘'  # "Not allowed" symbol


def is_valid_character(char: str) -> bool:
    """Check if a character has a glyph mapping."""
    return char in GLYPH_MAP or char.upper() in GLYPH_MAP


def get_cipher_description() -> str:
    """Return a formatted description of the cipher."""
    return """
╔════════════════════════════════════════════════════════════════════════════╗
║                    GLYPH-MAPPER PROTOCOL v1.0                             ║
║                        Master Cipher Table                                  ║
╚════════════════════════════════════════════════════════════════════════════╝

LOWERCASE LETTERS:
a=◆ b=◇ c=⬟ d=⬠ e=● f=○ g=■ h=□ i=▲ j=△ k=▼ l=▽ m=☆ n=★
o=◈ p=◉ q=⊙ r=⊕ s=⊗ t=◆ u=◈ v=◉ w=⬢ x=✕ y=✖ z=✗

UPPERCASE LETTERS:
A=◀ B=▶ C=▲ D=▼ E=☆ F=★ G=✦ H=✧ I=⬫ J=⬬ K=⬪ L=▬ M=▭ N=⬯
O=⬮ P=⬱ Q=⬲ R=⬳ S=▮ T=◮ U=⬲ V=⬳ W=⬴ X=⬵ Y=⬶ Z=⬷

PUNCTUATION & SYMBOLS:
. = ·    , = ‚    ! = ¡    ? = ¿    ' = ´    " = ″
; = §    : = ¶    - = —    [space] = [space]

NUMBERS:
0=◯ 1=⊡ 2=⊟ 3=⊞ 4=◧ 5=◨ 6=◩ 7=◪ 8=◫ 9=◬

═══════════════════════════════════════════════════════════════════════════════
DESIGN PHILOSOPHY:
- Geometric shapes inspired by modern tech aesthetics
- Each character is visually distinct and memorable
- Case sensitivity allows for 52 distinct letter forms
- Numbers and punctuation included for completeness
═══════════════════════════════════════════════════════════════════════════════
"""


if __name__ == "__main__":
    print(get_cipher_description())
    print("\nTotal characters mapped:", len(GLYPH_MAP))
