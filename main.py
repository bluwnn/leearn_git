# main.py
def add_note():
    note = input("Enter your note: ")
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    print("Note added!")

def view_notes():
    try:
        with open("notes.txt", "r") as f:
            notes = f.readlines()
            if not notes:
                print("No notes yet.")
            else:
                print("\nYour notes:")
                for i, note in enumerate(notes, start=1):
                    print(f"{i}. {note.strip()}")
    except FileNotFoundError:
        print("No notes found.")

def delete_note():
    view_notes()
    try:
        num = int(input("Enter the number of the note to delete: "))
        with open("notes.txt", "r") as f:
            notes = f.readlines()
        if 1 <= num <= len(notes):
            del notes[num-1]
            with open("notes.txt", "w") as f:
                f.writelines(notes)
            print("Note deleted!")
        else:
            print("Invalid note number.")
    except ValueError:
        print("Invalid input.")

def main():
    while True:
        print("\n1. Add Note\n2. View Notes\n3. Delete Note\n4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            delete_note()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
#hopefully this is working.