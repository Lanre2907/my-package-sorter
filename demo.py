from sorter import sort


def main():
    samples = [
        (10, 10, 10, 5),       # STANDARD
        (100, 100, 100, 5),    # SPECIAL (bulky by volume)
        (150, 10, 10, 5),      # SPECIAL (bulky by dimension)
        (10, 10, 10, 20),      # SPECIAL (heavy)
        (150, 100, 100, 20),   # REJECTED (bulky + heavy)
    ]

    for w, h, l, m in samples:
        result = sort(w, h, l, m)
        print(f"{(w, h, l, m)} -> {result}")


if __name__ == "__main__":
    main()