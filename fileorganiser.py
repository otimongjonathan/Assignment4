import os
import shutil
from pathlib import Path
from datetime import datetime
import re

class FileOrganizer:
    CATEGORIES = {
        "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", 
                     ".pptx", ".ppt", ".odt", ".rtf", ".tex", ".md", ".csv"],
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", 
                  ".tiff", ".ico", ".webp"],
        "Videos": [".mp4", ".avi", ".mov", ".mkv", ".wmv", ".flv", 
                  ".webm", ".m4v", ".3gp"],
        "Music": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma"],
        "Archives": [".zip", ".rar", ".tar", ".gz", ".7z", ".bz2", ".iso"],
        "Programs": [".exe", ".msi", ".dmg", ".sh", ".bat", ".appimage", ".deb"],
        "Code": [".py", ".js", ".html", ".css", ".cpp", ".java", ".json", 
                ".xml", ".yaml", ".yml", ".sql", ".php", ".rb", ".go"],
        "Spreadsheets": [".xls", ".xlsx", ".ods", ".csv"], 
        "PDF": [".pdf"],  
        "Other": []  
    }
    
    def __init__(self, target_dir=None):
        if target_dir is None:
            self.target_dir = Path.home() / "Downloads"
        else:
            self.target_dir = Path(target_dir)
        
        self._merge_categories()
        
        self.moved_count = 0
        self.skipped_count = 0
        self.errors = []
        
    def _merge_categories(self):
        if "PDF" in self.CATEGORIES:
            self.CATEGORIES["Documents"].extend(self.CATEGORIES["PDF"])
            del self.CATEGORIES["PDF"]
        
        if "Spreadsheets" in self.CATEGORIES:
            self.CATEGORIES["Documents"].extend(self.CATEGORIES["Spreadsheets"])
            del self.CATEGORIES["Spreadsheets"]
    
    def _get_category(self, filename: str) -> str:
        extension = Path(filename).suffix.lower()
        for category, extensions in self.CATEGORIES.items():
            if extension in extensions:
                return category
        return "Other"
    
    def _get_unique_filename(self, destination_path: Path) -> Path:
        if not destination_path.exists():
            return destination_path
        
        parent = destination_path.parent
        stem = destination_path.stem
        suffix = destination_path.suffix
        
        counter = 1
        while True:
            new_name = f"{stem}_{counter}{suffix}"
            new_path = parent / new_name
            if not new_path.exists():
                return new_path
            counter += 1
    
    def organize(self, dry_run=False):
        if not self.target_dir.exists() or not self.target_dir.is_dir():
            print(f"Error: '{self.target_dir}' is not a valid directory.")
            return
        
        print(f"\n{'='*60}")
        print(f"FILE ORGANIZER")
        print(f"{':'*60}")
        print(f"Target Directory: {self.target_dir}")
        print(f"Mode: {'DRY RUN (Preview Only)' if dry_run else 'ACTUAL MOVE'}")
        print(f"{':'*60}\n")
        
        if not dry_run:
            for category in self.CATEGORIES.keys():
                category_path = self.target_dir / category
                category_path.mkdir(exist_ok=True)
        
        items = list(self.target_dir.iterdir())
        
        if not items:
            print("The directory is empty. Nothing to organize.")
            return
        
        for item in items:
            if item.is_dir():
                continue
            
            if item.name.startswith('.'):
                print(f"Skipped hidden file: {item.name}")
                self.skipped_count += 1
                continue
            
            category = self._get_category(item.name)
            dest_folder = self.target_dir / category
            
            if dry_run:
                print(f"Would move: {item.name} -> {category}/")
                self.moved_count += 1
            else:
                try:
                    dest_path = dest_folder / item.name
                    dest_path = self._get_unique_filename(dest_path)
                    
                
                    shutil.move(str(item), str(dest_path))
                    print(f"Moved: {item.name} -> {category}/")
                    self.moved_count += 1
                    
                except PermissionError:
                    print(f"Permission denied: {item.name} (file may be in use)")
                    self.errors.append(f"Permission denied: {item.name}")
                except Exception as e:
                    print(f"Failed to move {item.name}: {e}")
                    self.errors.append(f"Failed to move {item.name}: {e}")

        self.print_summary(dry_run)
    
    def organize_by_date(self, dry_run=False):
        pass
    
    def print_summary(self, dry_run=False):
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
        
        if dry_run:
            print(f"Files that would be moved: {self.moved_count}")
        else:
            print(f"Files moved successfully: {self.moved_count}")
            print(f"Files skipped: {self.skipped_count}")
            if self.errors:
                print(f"Errors encountered: {len(self.errors)}")
                for error in self.errors[:5]:  
                    print(f"   - {error}")
                if len(self.errors) > 5:
                    print(f"   ... and {len(self.errors) - 5} more errors")
        
        print("="*60)

def main():
    print("\n" + "="*60)
    print("FILE ORGANIZER - Downloads Folder")
    print(":"*60)
    
    custom_dir = input("\nEnter directory path (press Enter for Downloads): ").strip()
    if custom_dir:
        organizer = FileOrganizer(custom_dir)
    else:
        organizer = FileOrganizer()
    
    
    while True:
        print("\n" + ":"*40)
        print("1. Organize files (preview first)")
        print("2. Organize files (move now)")
        print("3. Show current settings")
        print("4. Exit")
        print(":"*40)
        
        choice = input("Select option (1-4): ").strip()
        
        if choice == "1":
            print("\n Running dry run (preview only)...")
            organizer.organize(dry_run=True)
            confirm = input("\n Proceed with actual organization? (y/n): ").strip().lower()
            if confirm == 'y':
                organizer.organize(dry_run=False)
        
        elif choice == "2":
            print("\n Starting organization...")
            organizer.organize(dry_run=False)
        
        elif choice == "3":
            print(f"\nTarget Directory: {organizer.target_dir}")
            print(f" Categories: {', '.join(organizer.CATEGORIES.keys())}")
            
        elif choice == "4":
            print("\nThank you for using File Organizer. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()