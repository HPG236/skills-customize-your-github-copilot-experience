# 📘 Assignment: File I/O & Error Handling

## 🎯 Objective

Build a personal note-taking application that reads and writes to files while handling errors gracefully. Master file operations, exception handling, and building production-ready code that doesn't crash when things go wrong.

## 📝 Tasks

### 🛠️	Create a Note-Taking Application

#### Description
Build a command-line note-taking app that allows users to create, view, update, and delete notes stored in files. Implement comprehensive error handling to manage file permission issues, missing files, and invalid input.

#### Requirements
Completed program should:

- Load existing notes from a `notes.json` file (or create it if it doesn't exist)
- Display a menu with options: Create, View, Update, Delete, and List notes
- Create new notes with a title and content, saving them to the file
- View individual notes by title or list all notes
- Update note content by title
- Delete notes by title
- Save all changes to `notes.json` (using JSON format)
- Handle FileNotFoundError when the file doesn't exist gracefully
- Handle FilePermissionError and other IOError exceptions with appropriate error messages
- Validate user input and provide helpful feedback for invalid operations

#### Example
```
=== Note-Taking App ===
1. Create a note
2. View a note
3. Update a note
4. Delete a note
5. List all notes
6. Exit

Choose an option: 1
Enter note title: Python Tips
Enter note content: Remember to use type hints for clarity
Note saved successfully!

Choose an option: 5
Your notes:
- Python Tips
- Study Schedule
- Project Ideas

Choose an option: 2
Enter note title: Python Tips
Content: Remember to use type hints for clarity
```

### 🛠️	Optional: Enhancements

#### Description
Add advanced features to improve the application's robustness and user experience.

#### Requirements

- Add timestamps to notes (creation and last modified dates)
- Implement a backup feature that creates a timestamped backup of `notes.json`
- Add search functionality to find notes by keyword
- Support different file formats (e.g., save as `.txt` files instead of JSON)
- Add note categories/tags for better organization
- Implement data validation: ensure note titles are unique, handle very long content
