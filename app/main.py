import sys


def main():
    # TODO: Uncomment the code below to pass the first stage
    sys.stdout.write("$ ")
    program = True
    while program:
        command = input()
        if command == "exit":
            program = False
            break
        elif command.startswith("echo"):
            print(f"{command}")
        else:
            print(f"{command}: command not found")
        sys.stdout.write("$ ")

if __name__ == "__main__":
    main()
