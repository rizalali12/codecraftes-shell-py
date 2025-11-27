import sys


def main():
    # TODO: Uncomment the code below to pass the first stage
    sys.stdout.write("$ ")
    program = True
    executableCommand = {"echo", "exit"}
    while program:
        command = input()
        if command == "exit":
            program = False
            break
        elif command.startswith("echo"):
            splitCommand = command.split("echo ")
            print(f"{splitCommand[1]}")
        elif command.startswith("type"):
            splitCommand = command.split("type ")
            if splitCommand[1] in executableCommand:
                print(f"{splitCommand[1]} is a shell builtin")
            else:
                print(f"{splitCommand[1]}: command not found")
        else:
            print(f"{command}: command not found")
        sys.stdout.write("$ ")

if __name__ == "__main__":
    main()
