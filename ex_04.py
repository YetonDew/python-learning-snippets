# The players’ results are given as a list of tuples, where each tuple contains the player’s
# name, the number of points scored, and the game time. Sort this list
# • In ascending order according to the number of points scored.
# • If the number of points is the same — in descending order according to the
# game time.
# • If the number of points and game time are the same — alphabetically according
# to names, but case insensitive.
# Use a lambda as the argument key for sorting.
# For example, the program
# game = [ ('John'
# ('kevin'
# , 23, 79), ('adam'
# , 28, 100), ('Mary'
# , 23, 79),
# , 28, 95) ]
# print('Unsorted:', game)
# game.sort( <key> )
# print(' Sorted:', game)
# should print
# Unsorted: [('John', 23, 79), ('adam', 23, 79),
# ('kevin', 28, 100), ('Mary', 28, 95)]
# Sorted: [('adam', 23, 79), ('John', 23, 79),
# ('kevin', 28, 100), ('Mary', 28, 95)]


def main():
    game = [
        ('John', 23, 79),
        ('adam', 23, 79),
        ('Mary', 28, 95),
        ('kevin', 28, 100)
    ]
    print('Unsorted:', game)

    game.sort(key=lambda x: (x[1], -x[2], x[0].lower()))

    print(' Sorted:', game)


if __name__ == "__main__":
    main()
