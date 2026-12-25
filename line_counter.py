import sys

def count_lines(filename):
    with open(filename) as f:
        return sum(1 for line in f)

def print_file_content(filename):
    with open(filename) as f:
        print(f.read())

def main():
    if len(sys.argv) != 2:
        print("Usage: python line_counter.py <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    print_file_content(filename)
    print("Number of lines:", count_lines(filename))

if __name__ == "__main__":
    main()