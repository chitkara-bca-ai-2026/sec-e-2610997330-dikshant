import os

def box(title):
    print("\n" + "=" * 60)
    print(f"{title:^60}")
    print("=" * 60)

def get_document_statistics(filename):
    f = open('document.txt', 'r')

    lines = 0
    words = 0
    characters = 0

    for line in f:
        line = line.strip()
        lines += 1

        characters_in_line = len(line)
        characters += characters_in_line

        word = len(line.split())
        words += word

    print("=" * 15, 'DOCUMENT REPORT', "=" * 15)
    print(f'Target File      : document.txt')
    print(f'Total Lines      : {lines}')
    print(f'Total Words      : {words}')
    print(f'Total Characters : {characters}')
    print('=' * 47)

def display_document(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' does not exist.")
        return

    with open(filename, 'r') as f:
        lines = f.readlines()

    print(f"--- Document Preview ({filename}) ---")
    line_number = 0
    for line in lines:
        line_number += 1
        print(f"{line_number:>3} | {line.rstrip()}")

box('DOCUMENT STATISTICS ANALYZER')

while True:
    print('Select an operation:\n1. Calculate Document Statistics\n2. Display Document Content\n3. Exit')
    choice = int(input('Enter choice (1-3): '))
    if choice == 3:
        print('Thank you for using Document Statistics Analyzer. Goodbye!')
        break
    if choice == 1:
        print(f'{get_document_statistics('document.txt')}')
    if choice == 2:
        print(display_document('document.txt'))