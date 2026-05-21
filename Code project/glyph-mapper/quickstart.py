#!/usr/bin/env python3
"""
GLYPH-MAPPER PROTOCOL: Quick Start Guide
==========================================

A simple script showing the most common use cases.
Run this to see the system in action!
"""

from translator import GlyphTranslator
from visualizer import GlyphVisualizer

def main():
    print("\n" + "="*80)
    print("🔤 GLYPH-MAPPER PROTOCOL: QUICK START DEMO".center(80))
    print("="*80)
    
    translator = GlyphTranslator()
    visualizer = GlyphVisualizer()
    
    # Example 1: Basic Encoding
    print("\n" + "─"*80)
    print("EXAMPLE 1: Basic Encoding")
    print("─"*80)
    text = "Hello, World!"
    encoded, _ = translator.encode(text)
    print(f"Original:  {text}")
    print(f"Encoded:   {encoded}")
    
    # Example 2: Decoding (Bidirectional)
    print("\n" + "─"*80)
    print("EXAMPLE 2: Decoding (Reversible!)")
    print("─"*80)
    decoded, _ = translator.decode(encoded)
    print(f"Encoded:   {encoded}")
    print(f"Decoded:   {decoded}")
    print(f"Match:     {'✓ Perfect!' if decoded == text else '✗ Mismatch'}")
    
    # Example 3: With Numbers and Punctuation
    print("\n" + "─"*80)
    print("EXAMPLE 3: With Numbers & Punctuation")
    print("─"*80)
    text_complex = "I have 5 cats! They are awesome."
    encoded_complex, stats = translator.encode(text_complex)
    print(f"Original:  {text_complex}")
    print(f"Encoded:   {encoded_complex}")
    print(f"Coverage:  {stats['mapped_chars']}/{stats['total_chars']} characters mapped")
    
    # Example 4: Validation
    print("\n" + "─"*80)
    print("EXAMPLE 4: Text Validation")
    print("─"*80)
    test_texts = [
        "Python is cool",
        "Hello@World",
        "Test#123!",
    ]
    for test_text in test_texts:
        validation = translator.validate_text(test_text)
        status = "✓ Valid" if validation['is_valid'] else "✗ Invalid"
        print(f"{test_text:.<25} {status:.<15} Coverage: {validation['coverage']}")
    
    # Example 5: Console Visualization
    print("\n" + "─"*80)
    print("EXAMPLE 5: Console Visualization")
    print("─"*80)
    visualizer.display_console_side_by_side("Python", chunk_size=6)
    
    # Example 6: Character Statistics
    print("─"*80)
    print("EXAMPLE 6: Character Frequency Analysis")
    print("─"*80)
    text_for_analysis = "The quick brown fox"
    dist = translator.get_character_distribution(text_for_analysis)
    print(f"Text: {text_for_analysis}")
    print(f"\nMost frequent characters:")
    for char, count in list(dist.items())[:5]:
        glyph = translator.glyph_map[char]
        print(f"  '{char}' ({glyph}) - {count} times")
    
    # Example 7: Special Features
    print("\n" + "─"*80)
    print("EXAMPLE 7: Advanced Features")
    print("─"*80)
    
    # Skip unmapped characters
    text_with_special = "Email: test@example.com"
    print(f"Text with special chars: {text_with_special}")
    encoded_skip, skip_stats = translator.encode_with_skip_unmapped(text_with_special)
    print(f"Encoded (with placeholder): {encoded_skip}")
    print(f"Skipped {skip_stats['unmapped_chars']} special characters: {skip_stats['unmapped_list']}")
    
    # Final summary
    print("\n" + "="*80)
    print("✨ QUICK START COMPLETE!".center(80))
    print("="*80)
    print("""
For interactive mode, run:
    python main.py

For complete documentation, see:
    README.md

For advanced testing, run:
    python test_suite.py
""")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
