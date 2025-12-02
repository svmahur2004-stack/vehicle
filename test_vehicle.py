from vehicle import vehicle_details

def test_vehicle_details():
    vehicle_number = "KA25004"
    owner_name = "Ram"
    vehicle_type = "Car"
    year_of_manufacture = 2010
    expected_output = (
        "Vehicle Number: KA25004\n"
        "Owner Name: Ram\n"
        "Vehicle Type: Car\n"
        "Year of Manufacture: 2010\n"
    )
    actual_output = vehicle_details(vehicle_number, owner_name, vehicle_type, year_of_manufacture)
    assert actual_output == expected_output
