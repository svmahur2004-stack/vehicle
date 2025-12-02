import pytest

def vehicle_details(vehicle_number, owner_name, vehicle_type, year_of_manufacture):
    result = (
        f"Vehicle Number: {vehicle_number}\n"
        f"Owner Name: {owner_name}\n"
        f"Vehicle Type: {vehicle_type}\n"
        f"Year of Manufacture: {year_of_manufacture}\n"
    )
    return result

if __name__ == "__main__":
    vehicle_number = "KA25004"
    owner_name = "Ram"
    vehicle_type = "Car"
    year_of_manufacture = 2010
    print(vehicle_details(vehicle_number, owner_name, vehicle_type, year_of_manufacture))
