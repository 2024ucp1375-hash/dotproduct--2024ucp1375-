# vector_addition.py
# This program performs element-wise addition of two vectors (lists).

def add_vectors(a, b):
    """Return element-wise sum of two vectors."""
    if len(a) != len(b):
        raise ValueError("Vectors must be of the same length.")
    return [x + y for x, y in zip(a, b)]

def main():
    try:
        n = int(input("Enter the number of elements in the vectors: "))

        print("Enter elements of the first vector (space-separated):")
        vec1 = list(map(int, input().split()))
        print("Enter elements of the second vector (space-separated):")
        vec2 = list(map(int, input().split()))

        if len(vec1) != n or len(vec2) != n:
            raise ValueError("Number of elements entered does not match the specified size.")

        result = add_vectors(vec1, vec2)
        print("Resultant vector:", result)

    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()

