# ============================================================
#          PYTHON PROGRAMMING TASKS - ALL 5 SOLUTIONS
# ============================================================


# ─────────────────────────────────────────────────────────────
# TASK 1: Triangle Pattern (No Built-in Functions)
# ─────────────────────────────────────────────────────────────
def triangle_pattern(rows):
    print("TASK 1: Triangle Pattern")
    print("-" * 30)
    i = 1
    while i <= rows:
        j = 1
        while j <= i:
            print("*", end=" ")
            j += 1
        print()
        i += 1
    print()


# ─────────────────────────────────────────────────────────────
# TASK 2: Pyramid Pattern (No Built-in Functions)
# ─────────────────────────────────────────────────────────────
def pyramid_pattern(rows):
    print("TASK 2: Pyramid Pattern")
    print("-" * 30)
    i = 1
    while i <= rows:
        # Print leading spaces
        spaces = rows - i
        s = 0
        while s < spaces:
            print(" ", end="")
            s += 1
        # Print stars
        j = 1
        while j <= (2 * i - 1):
            print("*", end="")
            j += 1
        print()
        i += 1
    print()


# ─────────────────────────────────────────────────────────────
# TASK 3: Squares Based on User Input
# ─────────────────────────────────────────────────────────────
def squares_from_input():
    print("TASK 3: Squares Based on User Input")
    print("-" * 30)
    n = int(input("Enter a number to print squares up to: "))
    i = 1
    while i <= n:
        print(i, "x", i, "=", i * i)
        i += 1
    print()


# ─────────────────────────────────────────────────────────────
# TASK 4: Convert List to Cubes (Odd Numbers Only)
# ─────────────────────────────────────────────────────────────
def cubes_of_odd_numbers(numbers):
    print("TASK 4: Cubes of Odd Numbers")
    print("-" * 30)
    print("Original list:", numbers)
    result = []
    i = 0
    while i < len(numbers):
        if numbers[i] % 2 != 0:          # check odd
            result.append(numbers[i] ** 3)
        else:
            result.append(numbers[i])     # keep even numbers unchanged
        i += 1
    print("After cubing odd numbers:", result)
    print()


# ─────────────────────────────────────────────────────────────
# TASK 5: Diamond Pattern with Alphabets
# ─────────────────────────────────────────────────────────────
def diamond_alphabet(rows):
    print("TASK 5: Diamond Pattern with Alphabets")
    print("-" * 30)

    # --- Upper half (including middle) ---
    i = 1
    while i <= rows:
        # Leading spaces
        spaces = rows - i
        s = 0
        while s < spaces:
            print(" ", end="")
            s += 1
        # Alphabets: A B C ...
        char_code = 65          # ASCII for 'A'
        j = 1
        while j <= (2 * i - 1):
            print(chr(char_code), end="")
            if j < i:
                char_code += 1
            else:
                char_code -= 1
            j += 1
        print()
        i += 1

    # --- Lower half ---
    i = rows - 1
    while i >= 1:
        # Leading spaces
        spaces = rows - i
        s = 0
        while s < spaces:
            print(" ", end="")
            s += 1
        # Alphabets
        char_code = 65
        j = 1
        while j <= (2 * i - 1):
            print(chr(char_code), end="")
            if j < i:
                char_code += 1
            else:
                char_code -= 1
            j += 1
        print()
        i -= 1
    print()


# ─────────────────────────────────────────────────────────────
#                        MAIN PROGRAM
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":

    # Task 1 – Triangle
    triangle_pattern(5)

    # Task 2 – Pyramid
    pyramid_pattern(5)

    # Task 3 – Squares (interactive)
    squares_from_input()

    # Task 4 – Cubes of odd numbers
    my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    cubes_of_odd_numbers(my_list)

    # Task 5 – Diamond with alphabets
    diamond_alphabet(5)
