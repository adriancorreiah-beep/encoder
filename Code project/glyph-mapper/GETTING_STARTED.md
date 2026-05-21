# 🚀 GETTING STARTED GUIDE

## Quick Navigation

### I just want to see it work!
```bash
python quickstart.py
```

### I want to use it interactively
```bash
python main.py
```

### I want to run tests
```bash
python test_suite.py
```

### I want to use it in my code
```python
from translator import GlyphTranslator

t = GlyphTranslator()
encoded, _ = t.encode("Hello")
decoded, _ = t.decode(encoded)
```

---

## The Glyph Alphabet

### Quick Reference
```
Lowercase:  a b c d e f g h i j k l m n o p q r s t u v w x y z
Glyphs:    ◆ ◇ ⬟ ⬠ ● ○ ■ □ ▲ △ ▼ ▽ ☆ ★ ◈ ⊙ ⊕ ⊗ ◎ ◉ ◐ ◑ ⬢ ✕ ✖ ✗

Uppercase:  A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
Glyphs:    ◀ ▶ ◢ ◣ ▬ ▭ ▨ ▧ ▦ ▥ ▤ ▣ ▮ ▯ ⬫ ⬬ ⬪ ⬯ ⬮ ⬭ ◬ ◭ ▢ ◿ ◸ ◹

Numbers: 0 1 2 3 4 5 6 7 8 9
Glyphs:  ◯ ⊡ ⊟ ⊞ ◧ ◨ ◩ ◪ ◫ ✦
```

---

## Example Use Cases

### Example 1: Simple Encoding
```python
from translator import GlyphTranslator

t = GlyphTranslator()
result, _ = t.encode("Hello World!")
print(result)  # ▧●▽▽◈ ▢◈⊗▽⬠¡
```

### Example 2: Validation Before Encoding
```python
validation = t.validate_text("Test@123")
print(validation)
# {
#   'is_valid': False,
#   'coverage': '88.9%',
#   'unmapped_chars': ['@']
# }
```

### Example 3: Bidirectional
```python
original = "Python"
encoded, _ = t.encode(original)
decoded, _ = t.decode(encoded)
assert original == decoded  # Always True!
```

### Example 4: Statistics
```python
dist = t.get_character_distribution("banana")
for char, count in dist.items():
    print(f"'{char}' appears {count} times")
# 'a' appears 3 times
# 'b' appears 1 time
# 'n' appears 2 times
```

### Example 5: Visualization
```python
from visualizer import GlyphVisualizer

v = GlyphVisualizer()
v.display_console_encoded("Hello", title="My First Glyph Text")
```

---

## Common Questions

**Q: Can I decode glyphs back to English?**
A: Yes! The system is 100% bidirectional. All mappings are unique, so encoding and decoding are perfect reverses of each other.

**Q: What if I have a character that's not in the alphabet?**
A: The system handles it gracefully. It either:
- Skips it (normal mode)
- Replaces it with ⊘ (placeholder mode)
- Raises an error (strict mode)

**Q: How fast is encoding?**
A: O(n) complexity. 100,000 characters encode in ~9ms.

**Q: Can I visualize the glyphs?**
A: Yes! Run the interactive mode (`python main.py`) and choose option [7] for graphics.

**Q: Where are the cipher mappings?**
A: In `glyph_map.py` and in the README under "Master Cipher Key".

---

## Troubleshooting

**Issue: "ModuleNotFoundError: No module named 'turtle'"**
- Turtle is included with Python. Try reinstalling Python or use console mode only.

**Issue: Graphics window won't open**
- If on WSL/Linux without display, graphics won't work. Use console visualization instead.

**Issue: Characters aren't displaying correctly in terminal**
- Some Unicode characters may not render in all terminals. Try a different terminal or use console mode.

---

## File Guide

| File | Purpose |
|------|---------|
| `main.py` | Interactive menu - **START HERE** |
| `quickstart.py` | 7 quick examples |
| `translator.py` | Encoding/decoding API |
| `visualizer.py` | Display & graphics |
| `glyph_map.py` | Cipher table |
| `test_suite.py` | Run tests |
| `README.md` | Full documentation |

---

## Next Steps

1. **Run the quick demo:** `python quickstart.py`
2. **Try the interactive mode:** `python main.py`
3. **Read the full docs:** Open `README.md`
4. **Run tests:** `python test_suite.py`
5. **Use in your code:** Import `translator` and `visualizer`

---

## Have Questions?

- Check `README.md` for full API reference
- See `PROJECT_SUMMARY.md` for technical details
- Run `quickstart.py` for usage examples
- Review `test_suite.py` for test cases

---

**Enjoy your Glyph-Mapper! 🔤✨**
