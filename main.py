
"""
Author: Amelia Garza
GitHub Link: https://github.com/Amelia-SG/book-analyzer
Project: Book Analyzer (CS I Project)
Extra credit: Implement new feature:
    if choice == '6', new feature 'List books' will be executed: all books in the library are displayed.
"""

#import requests
import requests
import re
from collections import Counter


# -----------------------------
# INITIAL DATA
# -----------------------------

my_library = {
    "moby dick": "https://www.gutenberg.org/files/2701/2701-0.txt",
    "peter pan": "https://gutenberg.net.au/ebooks06/0608721.txt"
    
}


STOP_WORDS = set()
with open("EN-Stopwords.txt", "r") as file:
    for stop_word in file:
        STOP_WORDS.add(stop_word.strip().lower())


# -----------------------------
# FETCH BOOK
# -----------------------------

def fetch_book(url):
    """Download text from a URL."""
    try:
    
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    
    except requests.exceptions.RequestException as e:
        print("Error occurred:", e)
        return None

# -----------------------------
# CLEAN TEXT
# -----------------------------
def clean_text(raw_text):
    """Lowercase text and remove punctuation."""
    return re.findall(r'\b[a-z]{3,}\b', raw_text.lower())

# -----------------------------
# ANALYZE TEXT
# -----------------------------
def analyze_text(words):
    """Remove stop words and count frequencies."""
    filtered_words = [] 
    for w in words: 
        if w not in STOP_WORDS and len(w) > 2:   #checking len(w)> 2 to remove tiny words((is, to, at))
            filtered_words.append(w)

    return Counter(filtered_words).most_common(10)



# -----------------------------
# VISUALIZATION (BAR CHART)
# -----------------------------
def plot_results(stats, title):
    """Create a bar chart of word frequencies."""
    print(f"\n--- Top 10 Words in {title} ---\n")
    
    max_count = stats[0][1]

    for word, count in stats:
        bar_length = int((count / max_count) * 40)
        print(f"{word:<12} | {'█'*bar_length} ({count})")
    print(type(stats))  # Hint: it's a lists, so use a loop to print content 

# -----------------------------
# MENU SYSTEM
# -----------------------------
def main():
    while True:
        print("\n--- LIBRARY MANAGER ---")
        print(f"Current Books: {list(my_library.keys())}")
        print("1. Add New Book")
        print("2. Remove Book")
        print("3. Update Book URL")
        print("4. Analyze a Book")
        print("5. List Books")
        print("6. Exit")
        
        

        choice = input("\nSelect (1-6): ")

        if choice == '1':
            # Add new books to the dictionary (use this website: https://www.gutenberg.org/browse/scores/top)
                # (e.g., " The Hobbit " (with space) and "the hobbit" should be treated as the same book.) (1 point)
            name = input("Enter Book Title: ").strip().lower()
            url = input("Enter Gutenberg .txt URL: ").strip()

    
            if name == "" or url == "":
                print("Error: Book title or URL cannot be empty.")
            elif name in my_library:
                print(f"Error: '{name}' already exists in the library.")
            else:
                my_library[name] = url
                print(f"'{name}' added.")

        elif choice == '2':
            # Remove books from the dictionary
            name = input("Enter title to remove: ").strip().lower()
            
            if name in my_library:
                del my_library[name]
                print(f"'{name}' removed.")
            else:
                print("Book not found.")

        elif choice == '3':
            # UPDATE OPERATION
            name_input = input("Enter the book title to update: ").strip().lower()
            target_key = None  # Start with None in case we don't find it

            for k in my_library:
                if k.lower() == name_input:
                    target_key = k
                    break  # We found it, so stop looking

            if target_key:
                print(f"Current URL: {my_library[target_key]}")
                new_url = input("Enter new URL: ").strip()
                if new_url == "":
                    print("Invalid URL. Update cancelled.")
                else:
                    my_library[target_key] = new_url
                    print(f"'{target_key}' updated successfully.")
            else:
                print("Book not found.")

        elif choice == '4':
            name_input = input("Which book to analyze? ").strip().lower()
            
            target_key = None   # Start with None in case we don't find it
            for k in my_library:
                if k.lower() == name_input:
                    target_key = k
                    break      # We found it, so stop looking  

            if target_key:
                url = my_library[target_key]
                print(f"Fetching and analyzing '{target_key}'...")
                raw_text = fetch_book(url)

                if raw_text:
                    words = clean_text(raw_text)
                    stats = analyze_text(words)
                    plot_results(stats, target_key)
            else:
                print("Error: Book not found.")

        elif choice == '5': #New Feature
            print("Books in Library:")
            for book in my_library:
                print("-", book.title())
        
        elif choice == '6':
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
