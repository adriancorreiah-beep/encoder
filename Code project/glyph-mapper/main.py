"""
Glyph-Mapper Protocol: Main Application
========================================

Interactive user interface for the Glyph-Mapper Protocol.
Provides a menu-driven system for encoding, decoding, and visualization.
"""

from translator import GlyphTranslator
from visualizer import GlyphVisualizer
from glyph_map import get_cipher_description


class GlyphMapperApp:
    """Main application class for the Glyph-Mapper Protocol."""
    
    def __init__(self):
        """Initialize the application."""
        self.translator = GlyphTranslator()
        self.visualizer = GlyphVisualizer()
        self.running = True
    
    def display_main_menu(self) -> None:
        """Display the main menu."""
        print("\n" + "="*80)
        print("GLYPH-MAPPER PROTOCOL v1.0".center(80))
        print("="*80)
        print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                          MAIN MENU                                         ║
╚════════════════════════════════════════════════════════════════════════════╝

    [1] ENCODE Text (English → Glyphs)
    [2] DECODE Text (Glyphs → English)
    [3] View CIPHER TABLE
    [4] VALIDATE Text
    [5] STATISTICS (Character Distribution)
    [6] VISUALIZATION (Console Output)
    [7] GRAPHIC VISUALIZATION (Turtle Graphics)
    [8] DEMO MODE (Run Examples)
    [0] EXIT

═══════════════════════════════════════════════════════════════════════════════
        """)
    
    def menu_encode(self) -> None:
        """Handle encoding menu option."""
        print("\n" + "─"*80)
        print("ENCODE TEXT".center(80))
        print("─"*80)
        
        text = input("\nEnter the text you want to encode:\n> ")
        
        if not text:
            print("Error: Empty input.")
            return
        
        try:
            encoded, stats = self.translator.encode(text)
            
            print(f"\n{'Original Text:':.<40} {text}")
            print(f"{'Encoded Text:':.<40} {encoded}")
            print(f"\n{'Statistics:':.<40}")
            print(f"{'  Total Characters:':.<40} {stats['total_chars']}")
            print(f"{'  Mapped Characters:':.<40} {stats['mapped_chars']}")
            print(f"{'  Unmapped Characters:':.<40} {stats['unmapped_chars']}")
            
            if stats['unmapped_chars'] > 0:
                print(f"{'  Unmapped List:':.<40} {stats['unmapped_list']}")
                
                # Ask if user wants to retry with skip mode
                choice = input("\nUnmapped characters found. Skip them? (y/n): ").lower()
                if choice == 'y':
                    encoded_skip, stats_skip = self.translator.encode_with_skip_unmapped(text)
                    print(f"\nWith placeholder:")
                    print(f"{'Encoded Text:':.<40} {encoded_skip}")
            
            # Offer to copy to clipboard (pseudo)
            save_choice = input("\nSave to file? (y/n): ").lower()
            if save_choice == 'y':
                self._save_to_file(text, encoded)
        
        except Exception as e:
            print(f"Error during encoding: {e}")
    
    def menu_decode(self) -> None:
        """Handle decoding menu option."""
        print("\n" + "─"*80)
        print("DECODE TEXT".center(80))
        print("─"*80)
        
        text = input("\nEnter the glyph text you want to decode:\n> ")
        
        if not text:
            print("Error: Empty input.")
            return
        
        try:
            decoded, stats = self.translator.decode(text)
            
            print(f"\n{'Encoded Text:':.<40} {text}")
            print(f"{'Decoded Text:':.<40} {decoded}")
            print(f"\n{'Statistics:':.<40}")
            print(f"{'  Total Characters:':.<40} {stats['total_chars']}")
            print(f"{'  Mapped Characters:':.<40} {stats['mapped_chars']}")
            print(f"{'  Unmapped Characters:':.<40} {stats['unmapped_chars']}")
        
        except Exception as e:
            print(f"Error during decoding: {e}")
    
    def menu_cipher_table(self) -> None:
        """Display the cipher table."""
        print(get_cipher_description())
    
    def menu_validate(self) -> None:
        """Handle validation menu option."""
        print("\n" + "─"*80)
        print("VALIDATE TEXT".center(80))
        print("─"*80)
        
        text = input("\nEnter text to validate:\n> ")
        
        if not text:
            print("Error: Empty input.")
            return
        
        validation = self.translator.validate_text(text)
        
        print(f"\n{'Validation Result:':.<40} {'✓ VALID' if validation['is_valid'] else '✗ INVALID'}")
        print(f"{'Coverage:':.<40} {validation['coverage']}")
        print(f"{'Mapped Characters:':.<40} {validation['mapped_count']}")
        print(f"{'Unmapped Characters:':.<40} {validation['unmapped_count']}")
        
        if validation['unmapped_chars']:
            print(f"{'Unmapped List:':.<40} {validation['unmapped_chars']}")
    
    def menu_statistics(self) -> None:
        """Handle statistics menu option."""
        print("\n" + "─"*80)
        print("CHARACTER DISTRIBUTION".center(80))
        print("─"*80)
        
        text = input("\nEnter text to analyze:\n> ")
        
        if not text:
            print("Error: Empty input.")
            return
        
        dist = self.translator.get_character_distribution(text)
        
        print(f"\n{'Character':.<20} {'Glyph':.<10} {'Frequency':.<10} {'Percentage':.<10}")
        print("─"*50)
        
        total = sum(dist.values())
        for char, count in list(dist.items())[:20]:  # Show top 20
            glyph = self.translator.glyph_map.get(char, '?')
            percentage = (count / total) * 100
            print(f"{repr(char):.<20} {glyph:.<10} {count:.<10} {percentage:.1f}%")
    
    def menu_visualization(self) -> None:
        """Handle console visualization menu option."""
        print("\n" + "─"*80)
        print("CONSOLE VISUALIZATION".center(80))
        print("─"*80)
        
        text = input("\nEnter text to visualize:\n> ")
        
        if not text:
            print("Error: Empty input.")
            return
        
        print("\nVisualization Options:")
        print("  [1] Standard Display")
        print("  [2] Side-by-Side Comparison")
        print("  [3] Validation Report")
        
        choice = input("\nSelect option (1-3): ")
        
        if choice == '1':
            self.visualizer.display_console_encoded(text, title="Glyph Encoding")
        elif choice == '2':
            self.visualizer.display_console_side_by_side(text)
        elif choice == '3':
            self.visualizer.display_validation_report(text)
        else:
            print("Invalid option.")
    
    def menu_graphic_visualization(self) -> None:
        """Handle graphical visualization menu option."""
        print("\n" + "─"*80)
        print("GRAPHIC VISUALIZATION".center(80))
        print("─"*80)
        
        print("\nGraphic Options:")
        print("  [1] View Cipher Table")
        print("  [2] Draw Encoded Text")
        print("  [3] Animated Sequence")
        
        choice = input("\nSelect option (1-3): ")
        
        try:
            if choice == '1':
                self.visualizer.setup_turtle_screen()
                self.visualizer.draw_cipher_visualization()
                self.visualizer.show_graphic_window()
            elif choice == '2':
                text = input("Enter text to draw: ")
                if text:
                    self.visualizer.setup_turtle_screen()
                    self.visualizer.draw_glyph_text(text)
                    self.visualizer.show_graphic_window()
            elif choice == '3':
                text = input("Enter text for animation: ")
                if text:
                    self.visualizer.setup_turtle_screen()
                    self.visualizer.create_animated_sequence(text)
                    self.visualizer.show_graphic_window()
            else:
                print("Invalid option.")
        except Exception as e:
            print(f"Graphic error (Turtle may not be available): {e}")
    
    def menu_demo(self) -> None:
        """Handle demo mode."""
        print("\n" + "─"*80)
        print("DEMO MODE".center(80))
        print("─"*80)
        
        demo_texts = [
            "Hello World",
            "The quick brown fox jumps over the lazy dog.",
            "Python is awesome",
            "Glyph Mapper Protocol v1.0",
        ]
        
        print("\nDemonstrating with sample texts:\n")
        
        for text in demo_texts:
            self.visualizer.display_console_encoded(text)
            input("Press Enter to continue...")
    
    def _save_to_file(self, original: str, encoded: str) -> None:
        """Save encoded text to a file."""
        try:
            filename = f"output/glyph_output_{len(original)}_chars.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("="*80 + "\n")
                f.write("GLYPH-MAPPER PROTOCOL OUTPUT\n")
                f.write("="*80 + "\n\n")
                f.write(f"Original Text:\n{original}\n\n")
                f.write(f"Encoded Text:\n{encoded}\n")
                f.write("\n" + "="*80 + "\n")
            print(f"Saved to: {filename}")
        except Exception as e:
            print(f"Error saving file: {e}")
    
    def run(self) -> None:
        """Run the main application loop."""
        while self.running:
            self.display_main_menu()
            choice = input("Select an option (0-8): ").strip()
            
            if choice == '0':
                print("\nThank you for using Glyph-Mapper Protocol!")
                print("Goodbye! 👋")
                self.running = False
            elif choice == '1':
                self.menu_encode()
            elif choice == '2':
                self.menu_decode()
            elif choice == '3':
                self.menu_cipher_table()
            elif choice == '4':
                self.menu_validate()
            elif choice == '5':
                self.menu_statistics()
            elif choice == '6':
                self.menu_visualization()
            elif choice == '7':
                self.menu_graphic_visualization()
            elif choice == '8':
                self.menu_demo()
            else:
                print("\n❌ Invalid option. Please try again.")
            
            if choice != '0':
                input("\nPress Enter to continue...")


def main():
    """Entry point for the application."""
    app = GlyphMapperApp()
    app.run()


if __name__ == "__main__":
    main()
