"""Print a sample distance between two cities."""

from . import Point, distance_km


def main() -> None:
    paris = Point(48.8566, 2.3522)
    casablanca = Point(33.5731, -7.5898)
    print(f"{distance_km(paris, casablanca):.1f} km")


if __name__ == "__main__":
    main()
