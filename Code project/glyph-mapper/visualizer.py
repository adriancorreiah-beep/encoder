"""
Glyph-Mapper Protocol: Visualization Engine
=============================================

This module handles both Level 1 and Level 2 output:
- Level 1: Console-based character replacement with formatting
- Level 2: Graphical visualization using Python Turtle graphics
"""

import turtle
import time
from typing import Tuple
from translator import GlyphTranslator


class GlyphVisualizer:
    """Handles visualization of encoded text at multiple levels."""
    
    def __init__(self):
        """Initialize the visualizer."""
        self.translator = GlyphTranslator()
        self.screen = None
        self.turtle_obj = None
    
    # ========================================================================
    # LEVEL 1: CONSOLE OUTPUT
    # ========================================================================
    
    def display_console_encoded(self, text: str, title: str = "Glyph Text", 
                                show_mapping: bool = True) -> None:
        """
        Display encoded text in the console with formatting.
        
        Args:
            text: The English text to encode and display
            title: Title for the display
            show_mapping: Whether to show character mappings
        """
        encoded, stats = self.translator.encode(text)
        
        print("\n" + "="*80)
        print(f"  {title}".center(80))
        print("="*80)
        print(f"\nOriginal Text:")
        print(f"  {text}")
        print(f"\nEncoded Text:")
        print(f"  {encoded}")
        print(f"\nStatistics:")
        print(f"  Total Characters:  {stats['total_chars']}")
        print(f"  Mapped:            {stats['mapped_chars']}")
        print(f"  Unmapped:          {stats['unmapped_chars']}")
        
        if show_mapping and stats['unmapped_chars'] > 0:
            print(f"  Unmapped Chars:    {stats['unmapped_list']}")
        
        print("\nCharacter Mapping:")
        dist = self.translator.get_character_distribution(text)
        for char, count in sorted(dist.items(), key=lambda x: x[1], reverse=True)[:10]:
            glyph = self.translator.glyph_map.get(char, '?')
            print(f"  '{char}' → '{glyph}' (×{count})")
        
        print("="*80 + "\n")
    
    def display_console_side_by_side(self, text: str, chunk_size: int = 40) -> None:
        """
        Display original and encoded text side by side in chunks.
        
        Args:
            text: The text to display
            chunk_size: Number of characters per line
        """
        encoded, stats = self.translator.encode(text)
        
        print("\n" + "="*80)
        print("SIDE-BY-SIDE COMPARISON".center(80))
        print("="*80)
        
        # Split into chunks
        for i in range(0, len(text), chunk_size):
            orig_chunk = text[i:i+chunk_size]
            enc_chunk = encoded[i:i+chunk_size]
            
            print(f"Original: {orig_chunk:.<{chunk_size}}")
            print(f"Encoded:  {enc_chunk:.<{chunk_size}}")
            print()
        
        print("="*80 + "\n")
    
    def display_validation_report(self, text: str) -> None:
        """
        Display detailed validation report.
        
        Args:
            text: The text to validate
        """
        validation = self.translator.validate_text(text)
        
        print("\n" + "="*80)
        print("VALIDATION REPORT".center(80))
        print("="*80)
        print(f"\nInput Text: {text[:50]}{'...' if len(text) > 50 else ''}")
        print(f"\nValid:             {validation['is_valid']}")
        print(f"Coverage:          {validation['coverage']}")
        print(f"Mapped:            {validation['mapped_count']}")
        print(f"Unmapped:          {validation['unmapped_count']}")
        
        if validation['unmapped_chars']:
            print(f"Unmapped Chars:    {validation['unmapped_chars']}")
        
        print("="*80 + "\n")
    
    # ========================================================================
    # LEVEL 2: GRAPHICAL OUTPUT (TURTLE GRAPHICS)
    # ========================================================================
    
    def setup_turtle_screen(self, width: int = 1200, height: int = 600, 
                           title: str = "Glyph-Mapper Protocol") -> None:
        """
        Initialize Turtle graphics screen.
        
        Args:
            width: Screen width in pixels
            height: Screen height in pixels
            title: Window title
        """
        self.screen = turtle.Screen()
        self.screen.setup(width=width, height=height)
        self.screen.title(title)
        self.screen.bgcolor("white")
        
        self.turtle_obj = turtle.Turtle()
        self.turtle_obj.speed(0)
        self.turtle_obj.hideturtle()
    
    def draw_glyph_text(self, text: str, x_start: int = -500, y_start: int = 200,
                       font_size: int = 20, spacing: int = 40) -> None:
        """
        Draw encoded text using Turtle graphics.
        
        Args:
            text: The English text to encode and draw
            x_start: Starting x position
            y_start: Starting y position
            font_size: Font size for the glyphs
            spacing: Space between characters
        """
        if not self.screen or not self.turtle_obj:
            self.setup_turtle_screen()
        
        encoded, _ = self.translator.encode(text)
        
        # Draw title
        self.turtle_obj.penup()
        self.turtle_obj.goto(x_start, y_start + 100)
        self.turtle_obj.pendown()
        self.turtle_obj.write("Original Text:", font=("Arial", 14, "bold"))
        
        self.turtle_obj.penup()
        self.turtle_obj.goto(x_start, y_start + 50)
        self.turtle_obj.pendown()
        self.turtle_obj.write(text[:80], font=("Arial", 12, "normal"))
        
        # Draw encoded text
        self.turtle_obj.penup()
        self.turtle_obj.goto(x_start, y_start - 50)
        self.turtle_obj.pendown()
        self.turtle_obj.write("Encoded Text:", font=("Arial", 14, "bold"))
        
        self.turtle_obj.penup()
        self.turtle_obj.goto(x_start, y_start - 100)
        
        # Draw glyphs character by character
        x_pos = x_start
        y_pos = y_start - 100
        max_width = 1000
        
        for glyph in encoded:
            if x_pos > -500 + max_width:
                x_pos = x_start
                y_pos -= spacing
            
            self.turtle_obj.goto(x_pos, y_pos)
            self.turtle_obj.write(glyph, font=("Arial", font_size, "normal"))
            x_pos += spacing
    
    def draw_cipher_visualization(self, show_count: int = 26) -> None:
        """
        Draw a visual representation of the cipher table.
        
        Args:
            show_count: Number of letters to display (default: 26 for A-Z)
        """
        if not self.screen or not self.turtle_obj:
            self.setup_turtle_screen()
        
        self.screen.clear()
        self.turtle_obj.penup()
        
        # Title
        self.turtle_obj.goto(0, 250)
        self.turtle_obj.write("GLYPH-MAPPER CIPHER TABLE", font=("Arial", 18, "bold"), 
                             align="center")
        
        # Draw lowercase letters
        y = 180
        self.turtle_obj.goto(-500, y + 40)
        self.turtle_obj.write("LOWERCASE:", font=("Arial", 12, "bold"))
        
        x = -500
        y = 180
        col_width = 100
        row_height = 60
        
        for i, (char, glyph) in enumerate(sorted(self.translator.glyph_map.items())):
            if char.isupper() or char in ".,!?'\":;:- 0123456789":
                continue
            
            if i > 0 and i % 10 == 0:
                y -= row_height
                x = -500
            
            # Draw character and glyph
            self.turtle_obj.goto(x, y)
            self.turtle_obj.write(f"{char}→{glyph}", font=("Arial", 10, "normal"))
            x += col_width
        
        # Draw uppercase letters
        y = -50
        self.turtle_obj.goto(-500, y + 40)
        self.turtle_obj.write("UPPERCASE:", font=("Arial", 12, "bold"))
        
        x = -500
        y = -50
        
        for i, (char, glyph) in enumerate(sorted(self.translator.glyph_map.items())):
            if not char.isupper():
                continue
            
            if i > 0 and i % 10 == 0:
                y -= row_height
                x = -500
            
            self.turtle_obj.goto(x, y)
            self.turtle_obj.write(f"{char}→{glyph}", font=("Arial", 10, "normal"))
            x += col_width
    
    def create_animated_sequence(self, text: str, x: int = 0, y: int = 0,
                                speed: float = 0.1) -> None:
        """
        Create an animated display of glyphs appearing one by one.
        
        Args:
            text: The text to animate
            x: Starting x position
            y: Starting y position
            speed: Delay between glyphs in seconds
        """
        if not self.screen or not self.turtle_obj:
            self.setup_turtle_screen()
        
        encoded, _ = self.translator.encode(text)
        
        self.turtle_obj.penup()
        self.turtle_obj.goto(x, y)
        
        for glyph in encoded:
            self.turtle_obj.write(glyph, font=("Arial", 24, "normal"))
            time.sleep(speed)
            self.turtle_obj.forward(35)  # Move to next position
    
    def show_graphic_window(self) -> None:
        """Display the Turtle graphics window and wait for close."""
        if self.screen:
            self.screen.exitonclick()
    
    def close_graphic_window(self) -> None:
        """Close the Turtle graphics window."""
        if self.screen:
            self.screen.clear()
            turtle.done()


# ============================================================================
# DEMONSTRATION FUNCTIONS
# ============================================================================

def demo_level_1():
    """Demonstrate Level 1 console output."""
    visualizer = GlyphVisualizer()
    
    test_texts = [
        "Hello, World!",
        "The quick brown fox jumps over the lazy dog.",
        "Python is fun!",
    ]
    
    for i, text in enumerate(test_texts, 1):
        visualizer.display_console_encoded(text, title=f"Example {i}")
        visualizer.display_console_side_by_side(text)


def demo_level_2_basic():
    """Demonstrate Level 2 basic graphics output."""
    visualizer = GlyphVisualizer()
    visualizer.setup_turtle_screen()
    visualizer.draw_glyph_text("Hello World")
    visualizer.show_graphic_window()


def demo_level_2_cipher():
    """Demonstrate Level 2 cipher table visualization."""
    visualizer = GlyphVisualizer()
    visualizer.setup_turtle_screen()
    visualizer.draw_cipher_visualization()
    visualizer.show_graphic_window()


if __name__ == "__main__":
    demo_level_1()
    # Uncomment to test graphics:
    # demo_level_2_basic()
    # demo_level_2_cipher()
