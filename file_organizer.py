from pathlib import Path
import shutil

# Group common file extensions by category.
CATEGORIES = {'Images': {'.jpg', '.jpeg', '.png', '.gif'},
              'Documents': {'.pdf', '.docx', '.txt'},
              'Spreadsheets': {'.xlsx', '.csv'},
              'Videos': {'.mp4', '.mov'}, 'Archives': {'.zip', '.rar'}}

def organize(folder):
    # Only process files directly inside the selected folder.
    count = 0
    for file in list(folder.iterdir()):
        if not file.is_file() or file.is_symlink() or file.resolve() == Path(__file__).resolve():
            continue
        category = next((name for name, extensions in CATEGORIES.items()
                         if file.suffix.lower() in extensions), 'Other')
        destination = folder / category
        destination.mkdir(exist_ok=True)
        target = destination / file.name
        # Avoid overwriting existing files with the same name.
        number = 1
        while target.exists():
            target = destination / f'{file.stem}_{number}{file.suffix}'
            number += 1
        shutil.move(str(file), str(target))
        print(f'{file.name} -> {category}/{target.name}')
        count += 1
    print(f'Organized {count} file(s).')

if __name__ == '__main__':
    folder = Path(input('Enter the folder path to organize: ').strip().strip('"')).expanduser()
    if not folder.is_dir():
        print('Invalid folder path.')
    elif input('Move files into category folders? (y/n): ').lower() == 'y':
        try:
            organize(folder)
        except OSError as error:
            print(f'File operation failed: {error}')
    else:
        print('Cancelled.')
