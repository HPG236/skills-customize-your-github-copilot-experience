"""
Note-Taking Application Starter Code

This is a template for building a command-line note-taking app with file I/O 
and error handling. Complete the implementation to save and load notes from a file.
"""

import json
import os
from typing import Dict, List

NOTES_FILE = "notes.json"


def load_notes() -> Dict[str, str]:
    """
    Load notes from the JSON file.
    
    TODO: 
    - Try to open and read NOTES_FILE
    - If FileNotFoundError occurs, return an empty dict
    - If other IOError occurs, print an error message and return empty dict
    - Parse the JSON and return it
    """
    pass


def save_notes(notes: Dict[str, str]) -> bool:
    """
    Save notes to the JSON file.
    
    TODO:
    - Try to write notes to NOTES_FILE as JSON
    - If FilePermissionError occurs, print an error message
    - If other IOError occurs, print an error message
    - Return True on success, False on failure
    """
    pass


def create_note(notes: Dict[str, str]) -> None:
    """
    Create a new note and add it to the notes dictionary.
    
    TODO:
    - Prompt user for a note title
    - Check if title already exists
    - Prompt user for note content
    - Add to notes dictionary
    - Save notes and confirm success
    """
    pass


def view_note(notes: Dict[str, str]) -> None:
    """
    View a specific note by title.
    
    TODO:
    - Prompt user for note title
    - Check if note exists and display it
    - If not found, print a helpful message
    """
    pass


def update_note(notes: Dict[str, str]) -> None:
    """
    Update an existing note.
    
    TODO:
    - Prompt user for note title
    - If found, prompt for new content and update it
    - Save and confirm
    - If not found, print a helpful message
    """
    pass


def delete_note(notes: Dict[str, str]) -> None:
    """
    Delete a note by title.
    
    TODO:
    - Prompt user for note title
    - If found, remove it from notes
    - Save and confirm deletion
    - If not found, print a helpful message
    """
    pass


def list_notes(notes: Dict[str, str]) -> None:
    """
    Display all note titles.
    
    TODO:
    - If notes exist, display them as a numbered list
    - If no notes, print a message indicating the notes list is empty
    """
    pass


def main() -> None:
    """Main application loop."""
    print("=== Note-Taking App ===\n")
    
    # Load existing notes
    notes = load_notes()
    
    while True:
        print("\n1. Create a note")
        print("2. View a note")
        print("3. Update a note")
        print("4. Delete a note")
        print("5. List all notes")
        print("6. Exit")
        
        choice = input("\nChoose an option: ").strip()
        
        if choice == "1":
            create_note(notes)
        elif choice == "2":
            view_note(notes)
        elif choice == "3":
            update_note(notes)
        elif choice == "4":
            delete_note(notes)
        elif choice == "5":
            list_notes(notes)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
