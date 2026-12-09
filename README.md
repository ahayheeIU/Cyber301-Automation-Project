# Automatic File Organizer

## Project selected
This project is inspired by the Organizing Files chapter of [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/) by Al Sweigart.

## What it does
The script sorts files into Images, Documents, Spreadsheets, Videos, Archives, and Other folders based on their extensions. It uses Python's pathlib and shutil modules.

## How to run
1. Install Python 3.
2. Download file_organizer.py.
3. Create a test folder with copies of sample files.
4. Run `python file_organizer.py` in a terminal.
5. Enter the test folder path and type y to confirm.

## Challenges and solutions
A design challenge is preventing files with identical names from overwriting one another. The script adds a number to duplicate filenames. It also checks that the selected folder exists and handles uppercase extensions.

## Modifications
The project includes customizable file categories, confirmation before moving files, duplicate filename handling, and a count of organized files. It does not require external Python packages.
