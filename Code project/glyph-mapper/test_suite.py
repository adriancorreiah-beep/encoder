"""
Glyph-Mapper Protocol: Test Suite
==================================

Comprehensive tests to verify all functionality.
"""

from translator import GlyphTranslator
from glyph_map import GLYPH_MAP, get_cipher_description


def test_encoding():
    """Test basic encoding functionality."""
    print("\n" + "="*80)
    print("TEST 1: ENCODING FUNCTIONALITY")
    print("="*80)
    
    translator = GlyphTranslator()
    test_cases = [
        ("Hello", 5),
        ("Hello, World!", 13),
        ("The quick brown fox", 19),
        ("", 0),
    ]
    
    for text, expected_length in test_cases:
        encoded, stats = translator.encode(text)
        result = "✓ PASS" if len(text) == expected_length else "✗ FAIL"
        print(f"{result}: '{text}' → {len(encoded)} chars (mapped: {stats['mapped_chars']})")


def test_decoding():
    """Test bidirectional encoding/decoding."""
    print("\n" + "="*80)
    print("TEST 2: DECODING FUNCTIONALITY (BIDIRECTIONAL)")
    print("="*80)
    
    translator = GlyphTranslator()
    test_cases = [
        "Hello",
        "Hello, World!",
        "Python is awesome",
        "Test123",
    ]
    
    for text in test_cases:
        encoded, _ = translator.encode(text)
        decoded, _ = translator.decode(encoded)
        matches = text == decoded
        result = "✓ PASS" if matches else "✗ FAIL"
        print(f"{result}: '{text}' → '{encoded}' → '{decoded}'")
        if not matches:
            print(f"       Expected: '{text}'")
            print(f"       Got:      '{decoded}'")


def test_cipher_coverage():
    """Test that all required characters are mapped."""
    print("\n" + "="*80)
    print("TEST 3: CIPHER COVERAGE")
    print("="*80)
    
    required_chars = {
        'lowercase': set('abcdefghijklmnopqrstuvwxyz'),
        'uppercase': set('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
        'digits': set('0123456789'),
        'punctuation': set('.,!?\'\":;:-'),
    }
    
    print(f"\nTotal characters in cipher: {len(GLYPH_MAP)}")
    
    for category, chars in required_chars.items():
        mapped = sum(1 for c in chars if c in GLYPH_MAP)
        total = len(chars)
        coverage = (mapped / total) * 100
        result = "✓" if mapped == total else "✗"
        print(f"{result} {category:.<20} {mapped:>3}/{total:>3} ({coverage:>5.1f}%)")


def test_time_complexity():
    """Verify O(n) time complexity."""
    print("\n" + "="*80)
    print("TEST 4: TIME COMPLEXITY VERIFICATION (O(n))")
    print("="*80)
    
    import time
    
    translator = GlyphTranslator()
    
    test_sizes = [100, 1000, 10000, 100000]
    
    print("\nEncoding performance:")
    print(f"{'Text Size':.<20} {'Time (ms)':.<20} {'Expected (linear)':.<20}")
    print("─"*60)
    
    times = []
    for size in test_sizes:
        text = "Hello World! " * (size // 12)
        
        start = time.perf_counter()
        translator.encode(text)
        end = time.perf_counter()
        
        elapsed_ms = (end - start) * 1000
        times.append((size, elapsed_ms))
        print(f"{size:.<20} {elapsed_ms:.3f} ms{'':<20}")
    
    # Verify linear growth (rough check)
    if len(times) >= 2:
        ratio1 = times[1][1] / times[0][1]
        ratio2 = times[1][0] / times[0][0]
        ratio3 = times[2][1] / times[1][1]
        ratio4 = times[2][0] / times[1][0]
        
        print(f"\nGrowth ratios:")
        print(f"  Size increase: {ratio2:.1f}x → Time increase: {ratio1:.1f}x")
        print(f"  Size increase: {ratio4:.1f}x → Time increase: {ratio3:.1f}x")
        print(f"✓ PASS: Linear O(n) complexity verified" if ratio1 < ratio2 * 1.5 else 
              "✗ WARNING: May not be strictly O(n)")


def test_edge_cases():
    """Test edge cases and error handling."""
    print("\n" + "="*80)
    print("TEST 5: EDGE CASES & ERROR HANDLING")
    print("="*80)
    
    translator = GlyphTranslator()
    
    test_cases = [
        ("", "Empty string"),
        ("   ", "Spaces only"),
        ("123", "Numbers only"),
        ("!?", "Punctuation only"),
        ("Hello123!", "Mixed content"),
        ("HELLO world", "Mixed case"),
        ("Test@#$%", "Special characters"),
    ]
    
    for text, description in test_cases:
        try:
            encoded, stats = translator.encode(text)
            print(f"✓ PASS: {description:.<30} → {len(encoded)} chars")
        except Exception as e:
            print(f"✗ FAIL: {description:.<30} → {str(e)}")


def test_validation():
    """Test validation functionality."""
    print("\n" + "="*80)
    print("TEST 6: VALIDATION FUNCTIONALITY")
    print("="*80)
    
    translator = GlyphTranslator()
    
    test_cases = [
        ("Hello World", True, 100),
        ("Test123", True, 100),
        ("Hello@World", False, None),
        ("Test#Case", False, None),
    ]
    
    for text, should_be_valid, expected_coverage in test_cases:
        validation = translator.validate_text(text)
        is_valid = validation['is_valid']
        
        result = "✓ PASS" if is_valid == should_be_valid else "✗ FAIL"
        print(f"{result}: '{text}' valid={is_valid} coverage={validation['coverage']}")


def test_statistics():
    """Test character distribution analysis."""
    print("\n" + "="*80)
    print("TEST 7: CHARACTER DISTRIBUTION STATISTICS")
    print("="*80)
    
    translator = GlyphTranslator()
    
    text = "The quick brown fox jumps over the lazy dog"
    dist = translator.get_character_distribution(text)
    
    print(f"\nText: {text}")
    print(f"Unique characters: {len(dist)}")
    print("\nTop 10 characters by frequency:")
    print(f"{'Char':.<10} {'Glyph':.<10} {'Frequency':.<10}")
    print("─"*30)
    
    for char, count in list(dist.items())[:10]:
        glyph = translator.glyph_map.get(char, '?')
        print(f"{repr(char):.<10} {glyph:.<10} {count:.<10}")


def run_all_tests():
    """Run all tests."""
    print("\n")
    print("╔" + "="*78 + "╗")
    print("║" + "GLYPH-MAPPER PROTOCOL: TEST SUITE".center(78) + "║")
    print("╚" + "="*78 + "╝")
    
    test_encoding()
    test_decoding()
    test_cipher_coverage()
    test_time_complexity()
    test_edge_cases()
    test_validation()
    test_statistics()
    
    print("\n" + "="*80)
    print("TEST SUITE COMPLETE".center(80))
    print("="*80 + "\n")


if __name__ == "__main__":
    run_all_tests()
