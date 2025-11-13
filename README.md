# Smart House System

## Overview

This project implements a simple smart house management system, focusing on device management for devices such as cameras, lights, thermostats and a central management class.

Possible actions include:

- create devices
- toggle device status
- (dis-)connect devices (if possible)
- calculate power consumption
- generate descriptions

The `SmartHouseManagement` class can get device information, calculate total power usage and filter devices by type, location or connection status.

We have two main files:

- `smart_house.py`: core implementation logic like class definitions, methods, instatiation and method calling
- `test_smart_house.py`: testing classes and methods, including setup/teardown functions and test runner.

This solution was developed as part of assignment 1 for the Software Construction (L+E) HS 2025 course at the University of Zurich. And in collaboration with Merilin S. and Serena D.

## Folder Structure

As per assignment guidelines:

```output
smart-house-system/
├── README.md          # This file: explains the decisions taken in the source code and documents of our solution
├── smart_house.py     # Core implementation
└── test_smart_house.py # contains tests for the functions/methods of smart_house.py
```

## Design Choices

The design of our solution is heavily inspired by the lectures, and the book [_Software Design by Example_](https://third-bit.com/sdxpy/) by Greg Wilson. Particularly Chapter 2: "Objects and Classes", where Wilson demonstrates how OOP concepts can be implemented without using Python built-in classes.

For example, how we implemented **Classes:**

- using dictionaries instead of the built-in `class` keyword

  - applies for all classes: `Device`, `Connectable`, `Light`, `Camera`, `Thermostat`, `SmartHouseManagement`

- each dictionary includes:
  - methods
  - a `_classname` key for class name
  - a `_parent` key for inheritance (single, multiple as a list)
  - a `_new` key pointing to the constructor that initializes object instances

### Implementation `smart_house.py`

#### Implementation of the OOP backbone functions 
We use our created backbone to find classes, call their methods, and create new instances of a class.

**Object Instatiation: `make()` function**

This function searches for the class' constructor and passes on any positional or keyword arguments, such as the name or the location etc. Then it returns a dictionary of a class' instance with the arguments saved under the pre-defined keys such as "name" or "brightness".

**Method Calling: `call()` and `find()` functions**

`call()`

To be able to call a class' methods, we implemented the `call` function, which takes an instantiated object, the method name and the arguments needed for said method.
- In the `call` function, we call the `find` function.

`find()`
The `find` function searched for the method in the given class and then in its parent classes. 
- To do so, we instantiate an index and a the variable `parent_tracking`, which should in the first run save the list of parents to then traverse through it. This was done, because if we go to a class' parent class, this class no longer has the previous parent class saves, so we do not know what the second parent would have been.
- Next, while there is a class, we first check if the method is in said class. If not and the `parent_tracking` list is still "None", we set the list of parents as the value for `parent_tracking`, if the list has more than one parent, we take the $i^{th}$ parent and if there is only one, we use that one for the next iteration.
- If the `parent_tracking` is already a list of parents, then we first check if we are getting at the last parent of the subclass and if the parent class is also a subclass. If so, we set the `parent_tracking` class as the parent's parent class and set the index to -1, since it is increased by 1 at the end of the loop (setting it to 0). If we are not at the last item, or the parent class does not have further parent class, we just set the new parent class as the current one.
- If we get through the loop without returning anything, a `NotImplementedError` is raised.
- If the method is found, it is returned to the `call` function and is instantiated with the arguments.

#### Parent Class `Device`

This parent class is defined as a dictionary with its two abstract methods (`get_power_consumption`, `describe_device`), another method (`toggle_status`) and constructor.

The abstract method `get_power_consumption` is overwritten by the subclasses of Device, if the device itself is on, and if so, it calculates the total power consumed.

`describe_device`: it is also overwritten by the subclasses and simply gives a description of the current device.  
`toggle_status`: this function changes the status from “on” to “off” and vice versa.

#### Parent Class `Connectable`

This parent class adds the functionality of connecting a device to an IP address.

- connect(ip)`: it connects a device, the argument `ip` is optional, as we have set it to `ip = None`
- `is_connected`: it gives the status of the connection  
- `disconnect()`: it interrupts the connection.

#### Subclass `Light`

This subclass is defined as dictionary with a `_new` constructor (`light_new` function) that extends the `Device` parent class using the `make` function. It adds a `brightness` attribute and overrides the methods `get_power_consumption` and `describe_device` methods.

If the light is on, the power consumption is calculated as follows:

$$consumption = round(base\_power * \frac {brightness}{100})$$

If the light is off, then the power consumption is 0.

The `describe_device_light` method just returns an f-string with the needed data.

By overriding parent methods we are enforcing the concept of polymorphism; `Light` has specific behavior but can reuse `Device`'s `toggle_status`

#### Subclass `Thermostat`

This subclass is defined as dictionary with a `_new` constructor (`thermostat_new` function) that combines the parent classes `Device` and `Connectable` via `make`. We are adding `room_temperature` and `target_temperature`. Proportional to the temperature difference, it overrides `get_power_consumption` with `set_target_temperature`.

> **General note for the subclasses using the `make` function for inheritance and to handle parent initialization:**
> We have commented an alternative approach (both for `Light` and `Thermostat` subclasses) if we did not use the make function, the main difference is that we would manually merge the parent dictionaries.

If the light is on, the power consumption is calculated as follows:

$$consumption = base\_power ∗|target\_temperature−room \_ temperature|$$

If the light is off, then the power consumption is 0.

The `describe_device_thermostat` method just returns an f-string with the needed data. Here we additionally have the current connection status, which uses `Connectable`'s attributes.

We are using multiple inheritance via `[Device, Connectable]` in `_parent` managed by the `find` function.

#### Subclass `Camera`

In a dictionary the class is defined, its methods the constructor, class name and its parents. Above, the constructor method is created `camera_new`, which inherits from both Device and Connectable. Thereby, instead of just returning a dictionary directly, we use the make function for both parents and then merge the dictionaries with pipe symbols.
- The method `toggle_status`, `connect`, `disconnect` and `is_connected` are inherited.
- The method `get_power_consumption` is implemented. If the camera is on, the power consumption is calculated as follows:
  $$consumption = base\_power * resolution\_factor$$
- `describe_device` sets the variable of `connection_status`, which is just a more formatted string, based on the boolean returned by the object's "connected" key. Furthermore, the resolution is categorized into low, medium and high. Finally, a formatted string is returned with the object's name, type, location, status, resolution factor, and connection status.

#### Instances of `Device` Objects

- All instatiations and method calls are done under an if statement, which checks if we are running the code from that script, because we do not want these calls to be made when doing the testing later on.
- We use the implemented make function and instantiate objects from all subclasses with varying arguments.
- Then we print what different method calls return. We made sure to check the outputs after connecting to IPs and turning devices on and off.
- We also tried to format it in a clear way.

#### `SmartHouseManagement` Class

In the dictionary, we implemented all the methods, the classname, its parents and the constructor. The constructor `smarthouse_new` only returns the class, since all other arguments are directly used in the methods and are keyword arguments.

**`all_devices`**

This is a global list, that is initialited empty and filled by `make` when instatiating subclasses of `Device`.

**`is_subclass` Function**

This function first checks if the given class is Device as a sanity check and so we do not search for parents and then recursively checks if a class is a subclass of another by going through `_parent` and returning `True` if a match is found or if classes are identical.

Here we're handling multiple inheritance explicitly instead of the built-in class `is_subclass` and we can apply it in `make` for inheritance checking.

**`make` Function**

This function calls the class' `_new` constructor with arguments and adds instances to the list `all_devices` if the device is a subclass of Device.

Here we are mimicking the built-in `super()` and support multiple inheritance.

**`calculate_total_power_consumption` Method**

This method iterates over `all_devices` calling `get_power_consumption` on each, with optional filters for `search_type` and `search_room`. It returns a f-string witht the total.

**`get_all_device_description` Method**

This method collects and returns the descriptions of all devices. It uses the `describe_device` method of every subclass of Device (ex. Light, Camera, Thermostat) to return the right description. It also iterates through the parent class Device to filter the location using `search_room`.

**`get_all_connected_devices` Method**

This method returns a description of the connection status and power consumption.
It iterates through `get_power_consumption` of each Device subclass, checks for connected devices though attribute `connected` and also iterates through the attribute `status` of the parent class Device.

#### Instances of `SmartHouseManagement` objects

We instantiate one object of the class, since it receives no further arguments.
For the method calls, we decided to create four different types.
- First, we call the object's methods with no keyword arguments to see if it gets the power consumption of all devices that are on and the description of all devices.
- Next, the same is done for all devices of a certain type and then of a certain room. We also check for the outputs for certain device types in certain rooms.
- Finally, we check what devices are connected to an IP and on in general and which to a specific one.

#### Comparison: Power Consumption - before and after 
> Question from tbhe assignment sheet: Are the results something we would expect?

- After turning the `Light` object off, it is no longer counted for the total power consumption, but still outputted in the descriptions as expected.
- When setting the device type to `Camera` we also only get expected results, which also happens, when setting the location to `Bedroom` or using both arguments simultaneously.
- When changing values in a `Thermostat` object, we also get other results as expected.
    - Note: this is not in our submitted script, but we tested it.

### Implementation `test_smart_house.py`


#### Setup and Teardown Functions

For testing, we set a variable starting with `test_` to print when `--verbose` is set to `True`.

- The `setUp()` function defines variables in the global scope using the keyword `global`, then the variables are defined as class objects for testing. This function also clears the `all_devices` list to ensure that subclasses do not accumulate after each test.

- The `tearDown()` function takes the global variables and deletes them.

#### Testing Functionality & Error Cases

> See Chapter 6 of the Wilson's book

**`test_parents()`**

This test checks if the objects are instantiated with the correct parents, which ensures that inheritance was properly handled

**`test_toggle()`**

This function tests if the Device's `toggle_status` method correctly changes the status of a device and also to see if it is saved correctly in the class' dictionary. This is important, since power consumption is dependent on the device's status.

**`test_connect_ip`**

It checks whether the function `connect` under Connectable can connect a device to an IP address. In this case, we call the function `connect` and test if the device under the function `is_connected` really returns “connected”. As an example, the test checks the “connected” status of `test_kitchen_camera` with the IP address: 111.207.185.80.

**`test_disconnect_ip`**

It checks if the function `disconnect` under the class Connectable can disconnect a device from an IP address. First it connects the device, then calls `disconnect` and ensures that it returns the connection status “disconnected” in this case.

**`test_get_power_consumption_light`**

It checks that the function `get_power_consumption` calculates the power consumption of the subclass light (in our case a bathroom light) correctly.

**`test_get_power_consumption_off`**

It asserts that power consumption is 0 if a device is off (in our case: a bedroom light). It expects 0 from the function `get_power_consumption`.

**`test_describe_device_thermostat`**

It checks if the thermostat returns a string representing its description that includes its location, power status, temperature, and connection status. It calls the description from the `describe_device` function.

**`test_smart_house_normal_power`**

It calls the `calculate_total_power_consumption` function excluding any constraints regarding the device type or house room to calculate the total power consumption of the house.

**`test_smart_house_type_power`**

It calls the `calculate_total_power_consumption` function with the parameter `search_type`, meaning it returns the power consumption of a specific device, like camera for example.

**`test_smart_house_room_power`**

It calls the `calculate_total_power_consumption` function with the parameter `search_room`, meaning it returns the total power consumption in a specific room of the house, for example the bedroom.

**`test_smart_house_type_room_power`**

It calls the `calculate_total_power_consumption` function with both parameters `search_type` and `search_room` to compute the total power consumption of only a specific device in a specific room, for example camera in the bedroom.

**`test_smart_house_normal_descriptions`**

It calls only `get_all_device_descriptions` meaning: it returns the descriptions of all devices in the house.

**`test_smart_house_type_descriptions`**

It calls `get_all_device_descriptions`with `search_type`, so it only returns the description of one device, like the camera.

**`test_smart_house_room_descriptions`**

it calls `get_all_device_descriptions`with `search_room`, meaning it returns the description of the devices located in a specific room of the house, like the bedroom.

**`test_smart_house_type_room_descriptions`**

This test sets up devices, calls `get_all_device_descriptions` with `search_type='Camera'` and `search_room='Bedroom'`. It asserts if the result matched the expected string (we're stripping whitespace for comparison).

The setUp/tearDown ensures that there are no side effects produced between tests.

**`test_all_connected`**

This test connects a camera to an IP, calls `get_all_connected_devices` with that IP. It asserts if the result matched the expected string with power consumption and descriptions.

We're verifying the connection filtering and grouping by testing if `Connectable` and `SmartHouseManagement` are correctly integrated.

#### Testing Automation with Introspection

**`run_tests` Function**

We initialize a `test_results` dictionary where we have the three test states (pass, fail, error) and a `total_time variable` for printing. 

Then this function iterates over globals, finds all functions that start with `test_` and is callable, and executes it. It times the test states counts and supports the flags `--select` and `--verbose` via `argparse`. We can use the verbose flag to optionally print, because non-callable globals starting with `test_` were collected.

- Pass: if `test()` returns without raising any exception. The elapsed time for that test is added to `total_time`.
- Fail: if `test()` raises an `AssertionError`. The elapsed time for failed tests is NOT added to the `total_time`.
- Error: if `test()` raises any other Exception. The elapsed time for errored tests is NOT added to the `total_time`.


We are using introspection (via `globals`) to find the tests.

The filtering and verbose mode are optional.

#### Selective Test Execution

**`if __name__ == '__main__'`**

Here we parse command-line arguments, call `run_tests` with the user input and `variable_print` values.

> See Book Chapter 4

To make the test suite executable with options we are using `argparse` for CLI parsing.

It only runs when called directly, this way we ensure modularity.

Now you can run:

```bash
python test_smart_house.py --select light
python test_smart_house.py --verbose True
```

## Collaboration Strategy

Everyone solved the tasks on their own and then weekly meetings in person were set - one for each assignment part, where each task was discussed and solutions were merged. Each member pushed a comparable amount of tasks.

## Use of Generative AI

Generative AI was used for the sole purpose of assisting in troubleshooting.
