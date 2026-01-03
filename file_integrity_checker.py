import hashlib
import os
import sys


HASH_STORE_FILE = "hash_store.txt"
CHUNK_SIZE = 4096


def compute_file_hash(file_path):
   
    # Create a SHA-256 hash object
    sha256_hash = hashlib.sha256()
    
    try:
        # Open file in binary mode
        with open(file_path, "rb") as f:
            # Read the file in chunks to handle large files efficiently
            while True:
                chunk = f.read(CHUNK_SIZE)
                if not chunk:
                    break
                sha256_hash.update(chunk)
        
        # Return the hexadecimal representation of the hash
        return sha256_hash.hexdigest()
    
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        raise
    except IOError as e:
        print(f"Error reading file '{file_path}': {e}")
        raise


def save_hash(file_path):

    try:
        # Compute the hash of the file
        file_hash = compute_file_hash(file_path)
        
        # Save the hash to the hash store file
        with open(HASH_STORE_FILE, "w") as hash_file:
            hash_file.write(f"{file_path}\n")
            hash_file.write(f"{file_hash}\n")
        
        print(f"\n✓ Hash saved successfully!")
        print(f"  File: {file_path}")
        print(f"  Hash: {file_hash}")
        print(f"  Stored in: {HASH_STORE_FILE}\n")
        
    except Exception as e:
        print(f"\n✗ Failed to save hash: {e}\n")


def verify_hash(file_path):py 
    # Check if hash store file exists
    if not os.path.exists(HASH_STORE_FILE):
        print(f"\n✗ Error: Hash store file '{HASH_STORE_FILE}' does not exist.")
        print(f"  Please save a hash first using option 1.\n")
        return
    
    try:
        # Read the saved hash from the hash store
        with open(HASH_STORE_FILE, "r") as hash_file:
            saved_file_path = hash_file.readline().strip()
            saved_hash = hash_file.readline().strip()
        
        # Check if the file path matches
        if saved_file_path != file_path:
            print(f"\n⚠ Warning: Hash store contains hash for a different file.")
            print(f"  Stored file: {saved_file_path}")
            print(f"  Requested file: {file_path}")
            print(f"  Proceeding with verification anyway...\n")
        
        # Compute the current hash of the file
        current_hash = compute_file_hash(file_path)
        
        # Compare the hashes
        if current_hash == saved_hash:
            print(f"\n✓ File integrity verified!")
            print(f"  File: {file_path}")
            print(f"  Hash: {current_hash}")
            print(f"  Status: UNCHANGED\n")
        else:
            print(f"\n⚠ WARNING: File has been modified!")
            print(f"  File: {file_path}")
            print(f"  Saved hash:   {saved_hash}")
            print(f"  Current hash: {current_hash}")
            print(f"  Status: MODIFIED\n")
    
    except FileNotFoundError as e:
        print(f"\n✗ Error: Could not verify file. {e}\n")
    except Exception as e:
        print(f"\n✗ Error during verification: {e}\n")


def display_menu():
    print("=" * 50)
    print("       FILE INTEGRITY CHECKER")
    print("=" * 50)
    print("1) Save hash")
    print("2) Verify integrity")
    print("3) Exit")
    print("=" * 50)


def main():
    while True:
        display_menu()
        
        # Get user choice
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            # Save hash option
            file_path = input("\nEnter the file path to save hash: ").strip()
            if file_path:
                save_hash(file_path)
            else:
                print("\n✗ Error: File path cannot be empty.\n")
        
        elif choice == "2":
            # Verify integrity option
            file_path = input("\nEnter the file path to verify: ").strip()
            if file_path:
                verify_hash(file_path)
            else:
                print("\n✗ Error: File path cannot be empty.\n")
        
        elif choice == "3":
            # Exit option
            print("\nThank you for using File Integrity Checker. Goodbye!\n")
            sys.exit(0)
        
        else:
            # Invalid choice
            print("\n✗ Invalid choice. Please enter 1, 2, or 3.\n")


# Entry point of the script
if __name__ == "__main__":
    main()
