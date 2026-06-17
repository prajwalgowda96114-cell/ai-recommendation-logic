#!/usr/bin/env python3
"""
AI Recommendation Logic - A Simple Tag-Overlap Recommendation System.

This script takes a user's stated interests, matches them against a catalog of
items (movies, books, songs) using tag-overlap logic, and prints the top matching items
along with the matching tags.
"""

import sys
from typing import TypedDict, List, Set, Tuple

# --- ANSI Terminal Styling ---
# A premium design for CLI applications with clean, vivid colors.
class Color:
    HEADER: str = '\033[95m'    # Light magenta
    BLUE: str = '\033[94m'      # Ice blue
    CYAN: str = '\033[96m'      # Cyber cyan
    GREEN: str = '\033[92m'     # Emerald green
    YELLOW: str = '\033[93m'    # Pastel yellow
    RED: str = '\033[91m'       # Sunset red
    BOLD: str = '\033[1m'       # Bold white
    DIM: str = '\033[2m'        # Faded text
    UNDERLINE: str = '\033[4m'  # Underlined
    RESET: str = '\033[0m'      # Reset styling

# Enable ANSI colors natively in Windows Command Prompt/PowerShell if supported
if sys.platform == 'win32':
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        # ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
        # GetStdHandle(-11) is STD_OUTPUT_HANDLE
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except Exception:
        # If ctypes call fails, fallback to clean text without styling
        Color.HEADER = ""
        Color.BLUE = ""
        Color.CYAN = ""
        Color.GREEN = ""
        Color.YELLOW = ""
        Color.RED = ""
        Color.BOLD = ""
        Color.DIM = ""
        Color.UNDERLINE = ""
        Color.RESET = ""

# --- Item Catalog Structure ---
class CatalogItem(TypedDict):
    name: str
    type: str
    tags: List[str]

# 14 handpicked items (movies, books, songs) with 3-5 tags each.
CATALOG: List[CatalogItem] = [
    # Movies
    {"name": "The Matrix", "type": "Movie", "tags": ["sci-fi", "action", "cyberpunk", "futuristic"]},
    {"name": "Inception", "type": "Movie", "tags": ["sci-fi", "thriller", "mind-bending", "heist"]},
    {"name": "The Dark Knight", "type": "Movie", "tags": ["action", "superhero", "crime", "drama"]},
    {"name": "Interstellar", "type": "Movie", "tags": ["sci-fi", "space", "drama", "science"]},
    {"name": "Spirited Away", "type": "Movie", "tags": ["anime", "fantasy", "adventure", "family"]},
    {"name": "How to Train Your Dragon", "type": "Movie", "tags": ["fantasy", "adventure", "family", "dragons"]},
    {"name": "Dune", "type": "Movie", "tags": ["sci-fi", "space", "adventure", "epic"]},
    {"name": "Blade Runner 2049", "type": "Movie", "tags": ["sci-fi", "cyberpunk", "futuristic", "mystery"]},
    
    # Books
    {"name": "The Hobbit", "type": "Book", "tags": ["fantasy", "adventure", "magic", "classic"]},
    {"name": "1984", "type": "Book", "tags": ["dystopian", "classic", "sci-fi", "politics"]},
    {"name": "To Kill a Mockingbird", "type": "Book", "tags": ["classic", "literature", "drama", "justice"]},
    
    # Songs
    {"name": "Bohemian Rhapsody", "type": "Song", "tags": ["classic", "rock", "opera", "epic"]},
    {"name": "Stairway to Heaven", "type": "Song", "tags": ["classic", "rock", "acoustic", "epic"]},
    {"name": "Blinding Lights", "type": "Song", "tags": ["pop", "synthwave", "electronic", "catchy"]},
    {"name": "Hotel California", "type": "Song", "tags": ["classic", "rock", "guitar", "storytelling"]},
    {"name": "The Hobbit", "type": "Book", "tags": ["fantasy", "adventure", "magic", "classic"]},
    {"name": "Harry Potter", "type": "Book", "tags": ["fantasy", "magic", "adventure", "wizard"]},
{"name": "The Lord of the Rings", "type": "Book", "tags": ["fantasy", "adventure", "epic", "magic"]},
]

def show_welcome_banner() -> None:
    """Prints a beautiful, premium visual banner for the application."""
    print(f"\n{Color.HEADER}{'=' * 60}{Color.RESET}")
    print(f" {Color.BOLD}{Color.CYAN}* AI RECOMMENDATION LOGIC SYSTEM *{Color.RESET}")
    print(f" Discover movies, books, and songs based on your interests.")
    print(f"{Color.HEADER}{'=' * 60}{Color.RESET}\n")

def get_recommendations(user_interests: Set[str]) -> List[Tuple[CatalogItem, int, Set[str]]]:
    """
    Computes recommendation scores based on tag overlap.
    
    Parameters:
        user_interests (set): A set of lowercase interest tags input by the user.
        
    Returns:
        list: A sorted list of tuples (item_dict, score, matched_tags_set)
              with score > 0, sorted in descending order of score.
    """
    recommendations: List[Tuple[CatalogItem, int, Set[str]]] = []
    
    for item in CATALOG:
        # Match user interests with the item's tags (case-insensitive intersection)
        # item['tags'] are already stored in lowercase
        item_tags_set = set(item["tags"])
        matched_tags = item_tags_set.intersection(user_interests)
        score = len(matched_tags)
        
        # Keep track of only matching items (score > 0)
        if score > 0:
            recommendations.append((item, score, matched_tags))
            
    # Sort by score descending. In case of ties, sort by item name alphabetically.
    recommendations.sort(key=lambda x: (-x[1], x[0]["name"]))
    return recommendations

def run_recommender() -> None:
    """Main execution loop for the recommendation system CLI."""
    show_welcome_banner()
    
    while True:
        try:
            # Prompt user for input
            print(f"{Color.BOLD}What are you interested in today?{Color.RESET}")
            print(f"{Color.DIM}Enter tags separated by commas (e.g. sci-fi, rock, epic, space) or type 'exit' to quit:{Color.RESET}")
            user_input = input(f"{Color.CYAN}> {Color.RESET}").strip()
            
            # Check for exit commands
            if user_input.lower() in ["quit", "exit"]:
                print(f"\n{Color.YELLOW}Thank you for using the AI Recommendation Logic system! Goodbye!{Color.RESET}\n")
                break
                
            # Check if user accidentally pasted a shell/terminal command to run the script
            lowered_input = user_input.lower()
            if (
                user_input.startswith('&') or
                lowered_input.startswith('python ') or
                lowered_input.startswith('python3 ') or
                lowered_input.startswith('py ') or
                'python.exe' in lowered_input or
                'main.py' in lowered_input or
                (lowered_input.startswith('c:') and '.py' in lowered_input)
            ):
                print(f"\n{Color.YELLOW}[!] It looks like you pasted a terminal command into the running program.")
                print(f"To exit this program and return to your shell, type {Color.BOLD}'exit'{Color.RESET}{Color.YELLOW} or press Ctrl+C.{Color.RESET}\n")
                print(f"{Color.HEADER}{'=' * 60}{Color.RESET}\n")
                continue
                
            # Handle empty inputs safely
            if not user_input:
                print(f"\n{Color.RED}[!] Input cannot be empty. Please enter some tags or interests.{Color.RESET}\n")
                continue
            
            # Parse user interests (clean, normalize, and lowercase)
            user_interests = {
                interest.strip().lower() 
                for interest in user_input.split(",") 
                if interest.strip()
            }
            
            # Recheck if user only entered commas/spaces
            if not user_interests:
                print(f"\n{Color.RED}[!] Invalid input. Please enter valid search tags.{Color.RESET}\n")
                continue
                
            # Perform recommendation logic
            results = get_recommendations(user_interests)
            
            # Display Recommendations
            print(f"\n{Color.GREEN}Search tags analyzed: {Color.RESET}{', '.join(user_interests)}")
            print(f"{Color.DIM}{'-' * 60}{Color.RESET}")
            
            if not results:
                print(f"{Color.YELLOW}[!] No matches found. Try using different interests (e.g., sci-fi, rock, classic, adventure).{Color.RESET}")
            else:
                print(f"{Color.BOLD}* Top Matches For You:{Color.RESET}\n")
                
                # Show up to 5 recommendations
                top_results = results[:5]
                for idx, (item, score, matched_tags) in enumerate(top_results, 1):
                    # Style and highlight output
                    type_label = f"[{item['type']}]"
                    name_str = f"{Color.BOLD}{Color.CYAN}{item['name']}{Color.RESET}"
                    score_str = f"{Color.GREEN}Score: {score}{Color.RESET}"
                    matches_str = f"{Color.YELLOW}Matched tags: {', '.join(matched_tags)}{Color.RESET}"
                    
                    print(f" {idx}. {type_label:<8} {name_str:<40} {score_str}")
                    print(f"    -> {matches_str}\n")
            
            print(f"{Color.HEADER}{'=' * 60}{Color.RESET}\n")
            
        except (KeyboardInterrupt, EOFError):
            print(f"\n\n{Color.YELLOW}System interrupted. Goodbye!{Color.RESET}\n")
            break

if __name__ == "__main__":
    run_recommender()
