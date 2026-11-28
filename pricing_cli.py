import argparse

from pricing import total


def main():
    parser = argparse.ArgumentParser(description="Print the total price including tax.")
    parser.add_argument("price", type=float, help="price per unit")
    parser.add_argument("quantity", type=int, help="number of units")
    args = parser.parse_args()
    print(f"{total([(args.price, args.quantity)]):.2f}")


if __name__ == "__main__":
    main()
