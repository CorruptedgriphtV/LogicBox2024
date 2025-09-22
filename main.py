import time

def main():
    """
    Main function to run the MicroPython program.
    """
    print("Hello, World from MicroPython!")

    counter = 0
    while True:
        print(f"Loop iteration: {counter}")
        counter += 1
        time.sleep(1)

if __name__ == "__main__":
    main()
