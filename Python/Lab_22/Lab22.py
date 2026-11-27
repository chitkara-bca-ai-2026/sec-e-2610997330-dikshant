import os

def box(title):
    print("\n" + "=" * 60)
    print(f"{title:^60}")
    print("=" * 60)

def search_keyword(filename, keyword):
    if not os.path.exists(filename):
        print(f"File {filename} does not exist.")
        return
    total = 0
    print(f'--- Search result for "{keyword}" ---')

    with open(filename, 'r') as f:
        line_number = 0

        for line in f:
            line_number += 1

            if keyword.lower() in line.lower():
                oc = line.lower().count(keyword.lower())
                total += oc
                print(f'Line {line_number} ({oc} match): {line.strip()}')

    print(f'\n[FOUND] Total occurrences of "{keyword}": {total}')

def display_document(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' does not exist.")
        return

    print(f"--- Full Report ({filename}) ---")
    with open(filename, 'r') as f:
        line_number = 0

        for line in f:
            line_number += 1
            print(f"{line_number:>3} | {line.strip()}")

box('KEYWORD SEARCH UTILITY')

while True:
    print('Select an operation:\n1. Search Keyword in Document\n2. View Full Document\n3. Exit')
    choice = int(input('Enter choice (1-3): '))
    if choice == 3:
        print('Thank you for using Keyword Search Utility. Goodbye!')
        break
    if choice == 1:
        word = input('Enter keyword to search: ')
        print(search_keyword('result.txt', word))
    if choice == 2:
        print(display_document('result.txt'))