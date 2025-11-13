## Import all relevant classes, the make function to instantiate them and the call function to call methods for testing
from smart_house import all_devices, make, call, SmartHouseManagement, Device, Connectable, Camera, Light, Thermostat
import time
import argparse


###### For 3.8 we define some variables which start with test_ 
test_variable = "I am a global variable"

######## Helper functions ##########

# Create setup function to instantiate classes for testing
def setUp():
    """
    This function creates instance of classes in the global scope
    """
    # Sets variables in the global scope
    global test_kitchen_camera, test_bedroom_camera, test_bathroom_light, test_bathroom_thermostat, test_bedroom_light, test_smart_house

    # To make sure that the all_devices list does not accumulate, it's imported and clear for each test
    all_devices.clear()
    test_kitchen_camera = make(Camera, "Camera1", "Kitchen", 400, "on", 9)
    test_bedroom_camera = make(Camera, "Camera2", "Bedroom", 500, "on", 5)
    test_bathroom_light = make(Light, "Light1", "Bathroom", 300, "on", 70)
    test_bedroom_light = make(Light, "Light1", "Bedroom", 200, "off", 50)
    test_bathroom_thermostat = make(Thermostat, "Thermostat1", "Bathroom", 1200, "on", 18, 24)
    test_smart_house = make(SmartHouseManagement)
    
# Create setup function to instantiate classes for testing
def tearDown():
    """
    This function deletes instance of classes in the global scope
    """
    # Points variables to the global scope
    global test_kitchen_camera, test_bedroom_camera, test_bathroom_light, test_bathroom_thermostat, test_bedroom_light, test_smart_house
    
    # Delete variables
    del test_kitchen_camera
    del test_bedroom_camera
    del test_bathroom_light
    del test_bathroom_thermostat
    del test_bedroom_light
    del test_smart_house


######### test definitions #############

def test_parents():
    """
    This function tests if the object inherits from the correct parents
    """
    setUp()
    expected = [Device, Connectable]
    result = test_kitchen_camera["_class"]["_parent"]
    assert result == expected
    tearDown()

def test_toggle():
    """
    This function tests if the function toggle status in the class Device correctly turns a function on or off
    """
    setUp()
    expected = "on"

    # Turn bathroom light off
    call(test_bedroom_light, "toggle_status")
    result = test_bedroom_light["status"]

    assert result == expected
    tearDown()
    
def test_connect_ip():
    """
    This test looks if the connect function under the class Connectable is able to connect a device to an IP address
    """
    setUp()
    expected = "Connected"

    # Call connect function and check connection status
    call(test_kitchen_camera, "connect", "111.207.185.80")
    result = call(test_kitchen_camera, "is_connected")

    assert result == expected
    tearDown()

def test_diconnect_ip():
    """
    This test looks if the disconnect function under the class Connectable is able to disconnect a device from an IP address
    """
    setUp()
    expected = "Disconnected"

    # Call connect function and check connection status
    call(test_kitchen_camera, "connect", "111.207.185.80")
    call(test_kitchen_camera, "disconnect")
    result = call(test_kitchen_camera, "is_connected")

    assert result == expected
    tearDown()

def test_get_power_consumption_light():
    """
    This test asserts that the power consumption of the subclass light is computed correctly
    """
    setUp()
    # round(300 * (70 / 100))
    expected = 210

    result = call(test_bathroom_light, "get_power_consumption")

    assert result == expected
    tearDown()

def test_describe_device_thermostat():
    """
    This test assesses if the correct description is returned for an initiated thermostat device
    """
    setUp()
    expected = "The Thermostat1 of type Thermostat is located in the Bathroom, is currently on, and is currently set to 24 degrees Celsius in a 18 degree room. It is currently disconnected."

    result = call(test_bathroom_thermostat, "describe_device")

    assert result == expected
    tearDown()

def test_get_power_consumption_off():
    """
    This function tests if the power consumption is zero if a device is turned off
    """
    setUp()
    expected = 0

    result = call(test_bedroom_light, "get_power_consumption")

    assert result == expected
    tearDown()

def test_smart_house_normal_power():
    """
    This function tests to see if with no restrictions, the power consumption is correctly calculated
    """
    setUp()
    expected = "The total power consumption of all Devices is 13510"
    result = call(test_smart_house, "calculate_total_power_consumption") 
    assert result == expected
    tearDown()

def test_smart_house_normal_descriptions():
    """
    This function tests to see if with no restrictions, the correct device descriptions are provided.
    """
    setUp()
    expected = """Here you can find all the descriptions of the instantiated devices:
The Camera1 of type Camera is located in the Kitchen, is currently on, and is a medium resolution sensor. It is currently disconnected
The Camera2 of type Camera is located in the Bedroom, is currently on, and is a medium resolution sensor. It is currently disconnected
The Light1 of type Light is located in the Bathroom, is currently on, and is currently set to 70% brightness.
The Light1 of type Light is located in the Bedroom, is currently off, and is currently set to 50% brightness.
The Thermostat1 of type Thermostat is located in the Bathroom, is currently on, and is currently set to 24 degrees Celsius in a 18 degree room. It is currently disconnected."""
    result = call(test_smart_house, "get_all_device_descriptions") 

    # To make sure that the formatting is the same, I remove newlines and white spaces
    assert result.strip().replace("\n", "") == expected.strip().replace("\n", "")
    tearDown()


def test_smart_house_type_power():
    """
    This function tests to see if with the restriction on device type, the power consumption is correctly calculated
    """
    setUp()
    expected = "The total power consumption of Devices of type Camera is 6100"
    result = call(test_smart_house, "calculate_total_power_consumption", search_type="Camera") 

    assert result == expected
    tearDown()

def test_smart_house_type_descriptions():
    """
    This function tests to see if with the restriction on device type, the correct device descriptions are provided.
    """
    setUp()
    expected = """Here you can find all the descriptions of the instantiated devices:
The devices are of type Camera
The Camera1 of type Camera is located in the Kitchen, is currently on, and is a medium resolution sensor. It is currently disconnected
The Camera2 of type Camera is located in the Bedroom, is currently on, and is a medium resolution sensor. It is currently disconnected"""
    result = call(test_smart_house, "get_all_device_descriptions", search_type="Camera") 

    # To make sure that the formatting is the same, I remove newlines and white spaces
    assert result.strip().replace("\n", "") == expected.strip().replace("\n", "")
    tearDown()


def test_smart_house_room_power():
    """
    This function tests to see if with the restriction on device location, the power consumption is correctly calculated
    """
    setUp()
    expected = "The total power consumption of Devices that are located in Bedroom is 2500"
    result = call(test_smart_house, "calculate_total_power_consumption", search_room="Bedroom") 

    assert result == expected
    tearDown()

def test_smart_house_room_descriptions():
    """
    This function tests to see if with the restriction on device location, the correct device descriptions are provided.
    """
    setUp()
    expected = """Here you can find all the descriptions of the instantiated devices:
The devices are located in Bedroom
The Camera2 of type Camera is located in the Bedroom, is currently on, and is a medium resolution sensor. It is currently disconnected
The Light1 of type Light is located in the Bedroom, is currently off, and is currently set to 50% brightness."""
    result = call(test_smart_house, "get_all_device_descriptions", search_room="Bedroom") 

    # To make sure that the formatting is the same, I remove newlines and white spaces
    assert result.strip().replace("\n", "") == expected.strip().replace("\n", "")
    tearDown()

def test_smart_house_type_room_power():
    """
    This function tests to see if with the restriction on device type and location, the power consumption is correctly calculated
    """
    setUp()
    expected = "The total power consumption of Devices of type Camera and that are located in Bedroom is 2500"
    result = call(test_smart_house, "calculate_total_power_consumption", search_type="Camera", search_room="Bedroom") 

    assert result == expected
    tearDown()
    

def test_smart_house_type_room_descriptions():
    """
    This function tests to see if with the restriction on device type and location, the correct device descriptions are provided.
    """
    setUp()
    expected = """Here you can find all the descriptions of the instantiated devices:
The devices are of type Camera and are located in Bedroom
The Camera2 of type Camera is located in the Bedroom, is currently on, and is a medium resolution sensor. It is currently disconnected"""
    result = call(test_smart_house, "get_all_device_descriptions", search_type="Camera", search_room="Bedroom") 

    # To make sure that the formatting is the same, I remove newlines and white spaces
    assert result.strip().replace("\n", "") == expected.strip().replace("\n", "")
    tearDown()

def test_all_connected():
    """
    This function tests if only connected devices are returned. Here, if they are connected to the ip 111.207.185.80
    """
    setUp()
    expected = """Here you can find all the descriptions and total power consumption of the instantiated devices:
The devices are all connected to the IP 111.207.185.80
The Camera1 of type Camera is located in the Kitchen, is currently on, and is a medium resolution sensor. It is currently connected to 111.207.185.80
The total power consumption of connected Devices is 3600"""

    call(test_kitchen_camera, "connect", "111.207.185.80")

    result = call(test_smart_house, "get_all_connected_devices", "111.207.185.80")

    assert result.strip().replace("\n", "") == expected.strip().replace("\n", "")
    tearDown()

########## Run tests and time them #############

# Runs every test in a list and counts how many outcomes of each kind it sees
def run_tests(pattern=None, variable_print=False):
    # Trackers
    test_results = {"pass":0, "fail":0, "error":0}
    total_time = 0

    # store the global variables for iterating through the tests, since during testing the size of globals changes
    global_functions = list(globals().items())

    variables_name_test = []

    for (name, test) in global_functions: # Uses introspection to find the tests in globals()
        start_time = time.time()

        # First, check if element in global starts with test_
        if name.startswith("test_"): 
            # Check if it is a function
            if callable(test):
                # If the argument select is given, check that the pattern is in the function name
                if pattern is None or pattern in name:
                    try:
                        test() # Call the test function
                        stop_time = time.time() # Stop time after test is done
                        total_time += (stop_time - start_time) # Update total time
                        test_results["pass"] += 1 # Update passed tests
                        print(f"The test: {name}, passed and took {stop_time - start_time} seconds") # Print test result
                    except AssertionError: # If an assertion error occurs, the test failed
                        stop_time = time.time() 
                        test_results["fail"] += 1 # Update failed tests
                        print(f"The test: {name}, failed and took {stop_time - start_time} seconds") 
                    except Exception as e: # If any other error occurs, the test had an error
                        stop_time = time.time() 
                        test_results["error"] += 1 # Update error tests
                        print(f"An error occured in the test: {name} and it took {stop_time - start_time} seconds to run. The erros is {e}")
            else:
                # If the element is a variable starting with test_ store it
                variables_name_test.append((name, test))

            
    # If the argument verbose is given, print all the variables in global starting with test_
    if variable_print:
        print("The variables starting with test_")
        for name, var in variables_name_test:
            print(f"Variable: {name} - {var}")
        
    print("--------Test statistics-------")
    print(f"passed tests: {test_results['pass']}")
    print(f"failed tests: {test_results['fail']}")
    print(f"error occured: {test_results['error']}")
    print(f"total test runtime: {total_time} seconds")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--select", type=str, help="If given, runs only tests that match the given pattern.", default=None)
    parser.add_argument("--verbose", type=bool, help="If given, prints out all the variables that start with test_", default=False)
    args = parser.parse_args()
    run_tests(pattern=args.select, variable_print=args.verbose)

    # We tried the commands python test_smart_house.py --select light and python test_smart_house.py --verbose True
