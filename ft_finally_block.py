class GardenError(Exception):
    def __init__(self, message="Unknown garden error"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error"):
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing valid plants...")
    print("Opening watering system")
    opened: bool = True
    try:
        for plant in ["Tomato", "Lettuce", "Carrots"]:
            water_plant(plant)
    except PlantError as e:
        print("Caught PlantError: ", e)
        print(".. ending tests and returning to main")
    finally:
        if opened:
            print("Closing watering system\n")
            opened = False

    print("Testing invalid plants...")
    opened = True
    print("Opening watering system")
    try:
        for plant in ["Tomato", "lettuce"]:
            water_plant(plant)
    except PlantError as e:
        print("Caught PlantError:", e)
        print(".. ending tests and returning to main")

    finally:
        if opened:
            print("Closing watering system\n")
            opened = False


if __name__ == "__main__":
    test_watering_system()
    print("Cleanup always happens, even with errors!")
