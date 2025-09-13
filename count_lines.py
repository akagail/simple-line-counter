import os

def count_lines_of_code(project_path):
    """
    Count lines of code in a project directory.
    
    Args:
        project_path (str): Path to the project directory
        
    Returns:
        dict: Dictionary with total lines and breakdown by file type
    """
    # Define common code file extensions
    code_extensions = {
        '.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h', '.hpp',
        '.cs', '.php', '.rb', '.go', '.rs', '.swift', '.kt', '.scala',
        '.ts', '.jsx', '.tsx', '.vue', '.svelte', '.r', '.m', '.pl',
        '.sh', '.bash', '.zsh', '.fish', '.ps1', '.bat', '.sql', '.ipynb'
    }
    
    total_lines = 0
    file_counts = {}
    skipped_files = []
    
    for root, dirs, files in os.walk(project_path):
        # Skip common directories that usually don't contain source code
        dirs[:] = [d for d in dirs if d not in {
            '__pycache__', '.git', '.svn', 'node_modules', 'venv', 'env',
            '.pytest_cache', '.coverage', 'build', 'dist', 'target',
            'staticfiles', 'media', 'migrations'
        }]
        
        for file in files:
            filepath = os.path.join(root, file)
            
            # Get file extension
            _, ext = os.path.splitext(file)
            
            # Only process code files
            if ext.lower() in code_extensions:
                try:
                    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()
                        line_count = len(lines)
                        total_lines += line_count
                        
                        # Count by file type
                        if ext not in file_counts:
                            file_counts[ext] = 0
                        file_counts[ext] += line_count
                        
                except Exception as e:
                    skipped_files.append(f"{filepath}: {str(e)}")
            else:
                skipped_files.append(f"{filepath}: Not a code file")
    
    return {
        'total_lines': total_lines,
        'file_type_breakdown': file_counts,
        'skipped_files': skipped_files
    }

def main():
    """Main function to run the line counter."""
    print("Code Line Counter")
    print("=" * 50)
    
    # Get directory path from user input
    while True:
        project_path = input("Enter the path to your project directory: ").strip()
        
        # Handle common input patterns
        if project_path.lower() in ['', 'q', 'quit', 'exit']:
            print("Exiting...")
            return
        
        # Remove quotes if user accidentally included them
        project_path = project_path.strip('"\'')
        
        # Check if path exists
        if not os.path.exists(project_path):
            print(f" Directory not found: {project_path}")
            print("Please enter a valid directory path or type 'q' to quit.")
            continue
        
        # Check if it's actually a directory
        if not os.path.isdir(project_path):
            print(f" Path is not a directory: {project_path}")
            print("Please enter a valid directory path or type 'q' to quit.")
            continue
        
        break
    
    print(f"\n Scanning project at: {project_path}")
    print("=" * 50)
    
    try:
        results = count_lines_of_code(project_path)
        
        print(f"Total lines of code: {results['total_lines']:,}")
        print("\nBreakdown by file type:")
        print("-" * 30)
        
        for ext, count in sorted(results['file_type_breakdown'].items()):
            print(f"{ext:>8}: {count:>8,} lines")
        
        print(f"\nTotal files processed: {len(results['file_type_breakdown'])}")
        
        if results['skipped_files']:
            print(f"\nSkipped files: {len(results['skipped_files'])}")
            if len(results['skipped_files']) <= 10:  # Only show all if there are few
                for skipped in results['skipped_files']:
                    print(f"  - {skipped}")
            else:
                print("  (Too many to display - first 10 shown)")
                for skipped in results['skipped_files'][:10]:
                    print(f"  - {skipped}")
                print(f"  ... and {len(results['skipped_files']) - 10} more")
                
    except Exception as e:
        print(f" Error occurred: {e}")
    
    print("\n" + "=" * 50)
    print("Scan complete!")

if __name__ == "__main__":
    main()