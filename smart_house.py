###### Parent classes ##########

#### Device

# Methods
def get_power_consumption(obj: object) -> float:
    """
    Should be implemented by subclasses to compute the total power consumed by that device only if the device is on.
    If implemented, it overwrites this function.
    """
    # If it gets to function, it was not implemented in a subclass and thus we raise an error.
    raise NotImplementedError("Power consumption was not computed, since the device is off or this function is not implemented in the subclass")

def describe_device(obj: object) -> str:
    """
    Returns a description of the current device.
    Is overwritten by the subclasses.
    """
    # If it gets to function, it was not implemented in a subclass and thus we raise an error.
    raise NotImplementedError("Device description not available, since function is not implemented in the subclass")


def toggle_status(obj):
    """Change the status of device from 'on' to 'off' and vice versa."""
    if obj["status"] == "on":
        obj["status"] = "off"
    else:
        obj["status"] = "on"
        
    return f"Status of device has been switched to {obj["status"]}"
        
## Class definition
def device_new(name: str, location: str, base_power: float, status: str) -> object:
    """
    This function creates a new intance of the class Device, a parent class.

    Args:
        name (str): Name of the device.
        location (str): Location of the device.
        base_power (float): Base operating power of the device
        status (str): Is the device on/off.

    Returns:
        object: A new instance of the Device class
    """

    return {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
        "_class": Device,
    }

# Class defined as dictionary (its methods, constructor and parent classes)
Device = {
    "get_power_consumption": get_power_consumption,
    "describe_device": describe_device,
    "toggle_status": toggle_status,
    "_classname": "Device",
    "_parent": None,
    "_new": device_new
}

#### Connectable

# Methods
def connect(obj: object, ip: str) -> str:
    """Connect this object to the specified ip address."""
    obj["ip"] = ip # set the ip address
    obj["connected"] = True # set connection status to True
    return f"Connected to {ip}"

def disconnect(obj: object) -> str:
    """Disconnects this object from the connection."""
    obj["connected"] = False # set connection status to False
    return "Disconnected"

def is_connected(obj: object) -> bool:
    """Returns the current connection status."""
    if obj["connected"]:
        return "Connected"
    return "Disconnected"

## Class definition
# We set the connected attribute as a default argument, since new devices are always disconnected
def connectable_new(ip=None, connected = False) -> object:
    """
    This function creates a new instance of the class Connectable, a parent class.

    Args:
        connected (bool): Returns connection status ad boolean.
        ip (str): The address which the object is connected to

    Returns:
        object: A new instance of the Connected class
    """
    # If the object is not connected, the ip address is None
    return {
        "connected": connected,
        "ip": ip,
        "_class": Connectable
    }
    
# Class defined as dictionary (its methods, constructor and parent classes)
Connectable = {
    "connect": connect,
    "disconnect": disconnect,
    "is_connected": is_connected,
    "_classname": "Connectable",
    "_parent": None,
    "_new": connectable_new
}


def light_new(name: str, location: str, base_power: float, status: str, brightness: int):
    """Creates a new instance of the class Light, which inherits from Device."""
    # We use the make function to create a new instance of the parent class Device
    return make(Device, name, location, base_power, status)|{
        "brightness": brightness,
        "_class": Light,
    }

# Alternative if we did not use the make function:

#def Light(name: str, location: str, base_power: float, status: str, brightness: int):
#    obj = Device(name, location, base_power, status)
#    obj["brightness"] = brightness
#    obj["get_power_consumption"] = get_power_consumption_light
#    obj["describe_device"] = describe_device_light
#    return obj

def get_power_consumption_light(obj):
    """Returns the total power consumed by the smart light."""
    if obj["status"] == "on":
        # round the power consumption to avoid float values 
        return round(obj["base_power"] * (obj["brightness"] / 100))
    else:
        # If the light is off, it consumes no power
        return 0
    
def describe_device_light(obj):
    """Returns a description of the smart light."""
    return f"The {obj['name']} of type {obj["_class"]["_classname"]} is located in the {obj['location']}, is currently {obj['status']}, and is currently set to {obj['brightness']}% brightness."

# Class defined as dictionary (its methods, constructor and parent classes)
Light = {
    "get_power_consumption": get_power_consumption_light,
    "describe_device": describe_device_light,
    "_classname": "Light",
    "_parent": Device,
    "_new": light_new
}

# Alternative if we did not use the make function:

#def Thermostat(name: str, location: str, base_power: float, status: str, room_temperature: int, target_temperature: int):
#    device_dict = Device(name, location, base_power, status)
#    connectable_dict = Connectable()
#    
#    obj = {}
#    for key, value in device_dict.items():
#        obj[key] = value
#    for key, value in connectable_dict.items():
#        obj[key] = value
#    
#    obj["room_temperature"] = room_temperature
#    obj["target_temperature"] = target_temperature
#    obj["get_power_consumption"] = get_power_consumption_thermostat
#    obj["describe_device"] = describe_device_thermostat
#    obj["set_target_temperature"] = set_target_temperature
#    obj["get_target_temperature"] = get_target_temperature
#    return obj


def thermostat_new(name: str, location: str, base_power: float, status: str, room_temperature: int, target_temperature: int, ip=None, connected=False):
    """Creates a new instance of the class Thermostat, which inherits from Device and Connectable."""
    # We use the make function to create a new instance of the parent classes Device and Connectable
    return make(Device, name, location, base_power, status) | make(Connectable, connected, ip) | {
        "room_temperature": room_temperature,
        "target_temperature": target_temperature,
        "_class": Thermostat
    }
    
def get_power_consumption_thermostat(obj):
    """Returns the total power consumed by the smart thermostat."""
    if obj["status"] == "on":
        # the power consumption is proportional to the difference between the target and room temperature
        return obj["base_power"] * abs(obj["target_temperature"] - obj["room_temperature"])
    else:
        # If the thermostat is off, it consumes no power
        return 0

def describe_device_thermostat(obj):
    """Returns a description of the smart thermostat."""
    # Define connection status:
    connection_status = f"connected to server {obj['ip']}." if obj["connected"] else "disconnected."
    return f"The {obj['name']} of type {obj["_class"]["_classname"]} is located in the {obj['location']}, is currently {obj['status']}, and is currently set to {obj['target_temperature']} degrees Celsius in a {obj['room_temperature']} degree room. It is currently {connection_status}"

def set_target_temperature(obj, temperature: int):
    """Sets the target temperature of the thermostat."""
    obj["target_temperature"] = temperature # set the new target temperature
    return obj["target_temperature"]

def get_target_temperature(obj):
    """Returns the target temperature of the thermostat."""
    return obj["target_temperature"]

# Class defined as dictionary (its methods, constructor and parent classes)
Thermostat = {
    "get_power_consumption": get_power_consumption_thermostat,
    "describe_device": describe_device_thermostat,
    "set_target_temperature": set_target_temperature,
    "get_target_temperature": get_target_temperature,
    "_classname": "Thermostat",
    "_parent": [Device, Connectable],
    "_new": thermostat_new
}

####### Camera subclass #####

## Class methods
def get_power_consumption(obj: object) -> int | float:
    """
    This function returns the total power consumed by a smart camera.
    """
    if obj["status"] == "on":
        # the power consumption is proportial to the resolution factor
        return obj["base_power"] * obj["resolution_factor"]
    else:
        # if the camera is off, it consumes no power
        return 0

def describe_device(obj: object) -> str:
    """
    This function returns a string that identifies the name of the device, its type, the room that
    its in and the resolution factor (“low” for values < 5, “medium” for values 5 ≤resolution f actor <
    10 and high for values ≥10. For these objects, it will also print the current connection status
    (either disconnected, or connected along with the connection address).
    """
    # Define connection status
    if obj["connected"] is True:
        connection_status =  f"connected to {obj["ip"]}"
    else:
        connection_status =  "disconnected"

    # Define resolution factor category
    if obj["resolution_factor"] < 5:
        resolution_factor = "low"
    elif obj["resolution_factor"] >= 5 and obj["resolution_factor"] < 10:
        resolution_factor = "medium"
    else:
        resolution_factor = "high"
    
    return f"The {obj["name"]} of type {obj["_class"]["_classname"]} is located in the {obj["location"]}, is currently {obj["status"]}, and is a {resolution_factor} resolution sensor. It is currently {connection_status}"


## Class definition
def camera_new(name: str, location: str, base_power: float, status: str, resolution_factor: int, connected=False, ip=None) -> object:
    """
    This function creates a new instance of the class Camera, which inherits from Device and Connectable.

    Args:
        name (str): Name of the camera.
        location (str): Location of the camera.
        base_power (float): Base operating power of the camera.
        status (str): Is the camera on/off.
        connected (bool): Connection status of the camera.
        ip (str): IP address of the object the camera is connected to.
        resolution_factor (int): Used to be able to get the camera's power consumption.


    Returns:
        object: A new instance of the Camera class
    """

    return make(Device, name, location, base_power, status) | make(Connectable, connected, ip) | {
        "resolution_factor": resolution_factor,
        "_class": Camera
    }

# Here the class Camera is defined as a dictionary (its methods, constructor and parent classes)
Camera = {
    "get_power_consumption": get_power_consumption,
    "describe_device": describe_device,
    "_classname": "Camera",
    "_parent": [Device, Connectable],
    "_new": camera_new
}

####### Finding classes, calling their methods and creating new instances of a class #########

def find(cls:str, method_name: str):
    """
    This function searches through the class and their parent classes in a loop for a method.

    Args:
        cls(str): Class we are searching the method in.
        method_name (str): Defines a function name that can either be found in the given class or their parent class.

    Returns:
        function: Desired class method to be called
    """
    # Here we define tracking varibles, i to traverse through the parents
    # parents_tracking saves the list of parents from the subclass, so it is not forgotten, when getting to the first parent
    i = 0
    parents_tracking = None
    
    # While we still have a class
    while cls is not None:
        # We check if the method is in that class
        if method_name in cls:
            return cls[method_name]
        # If we already saved the parents from the subclass, we iterate to the next parent
        elif isinstance(parents_tracking, list):
            
            # This handles the case of a parent class also being a subclass, so we need to set the parent_tracking as the parent's parents
            # We do that when we get to the last parent of the current subclass
            if len(parents_tracking) - 1 == i and cls["_parent"] is not None:
                # We set the class as the last parent in the list
                cls = parents_tracking[i]
                # We save the current class' parents as the new list to search
                parents_tracking = cls["_parent"]
                # We set i to -1 to then after this loop, have i = 0 again, starting at the first parent of this class
                i = -1
            else:
                # If we are not at the end of the parent list or this class isn't a subclass
                cls = parents_tracking[i]
        else:
        # If we are still at the first subclass we save the parents
            parents_tracking = cls["_parent"]
            # If the parents is a list, we look at the first parent of it
            if isinstance(cls["_parent"], list):
                cls = cls["_parent"][i]
            else:
            # If there is only one parent, we take that one
                cls = cls["_parent"]

        # We increment the index by one to traverse through the parents list of the first subclass
        i += 1

    raise NotImplementedError(f"Method {method_name} is not implemented")


def call(obj: object, method_name: str, *args, **kwargs):
    """
    This function uses the find function to search for a class method and calls it with the object and the given arguments.
    This function is implemented to allow for variable amount of positional arguments (*args) and keyword arguments (**kwargs).

    Arguments:
        obj (object): Instance of a class
        method_name(str): method to be called with the object
    
    We added the **kwargs argument, to allow for the collection of keyword arguments
    """  
    method = find(obj["_class"], method_name)
    return method(obj, *args, **kwargs)

# List to keep track of all devices created
all_devices = []

def is_subclass(cls, parent_cls):
    """This function checks if a class is a subclass or equal to another class"""
    # If they are the same class, return True
    if cls == parent_cls:
        return True
    
    # If the class has no parent, return False
    parent = cls.get("_parent")
    if parent is None:
        return False
    
    # If the parent is not a list, make it a list
    if not isinstance(parent, list):
        parent = [parent]
    
    # Check each parent recursively
    for p in parent:
        if is_subclass(p, parent_cls):
            return True
    
    # If no parent matched, return False
    return False

def make(cls, *args, **kwargs) -> object:
    """
    This function searches for the function to make a new object of a given class and 
    calls it, returning the new class instance.

    Returns:
        object: Desired class instance
    """
    # Find the constructor function of the class
    obj = cls["_new"](*args, **kwargs)
    # If the class is a subclass of Device, add it to the all_devices list
    if is_subclass(cls, Device) and cls is not Device:
        all_devices.append(obj)
    return obj

######### SmartHouseManagement class ###############

def calculate_total_power_consumption(obj:object, search_type=None, search_room=None) -> float:
    """
    Calculates and returns the total power consumption of all devices using the get power consumption() methods from the Device subclasses.

    Args:
        search_type (str, optional): If set to a certain device, 
            the calculation of the power consumption and description is based only on those types of devices. 
            Defaults to None.
        search_room (str, optional): If set to a certain location, 
            the calculation of the power consumption and description is based only on devices in that location. 
            Defaults to None.
    """
    total_power_consumption = 0
    
    # If both search type and search room are defined
    if search_type is not None and search_room is not None:
        for instance in all_devices:
            if instance["_class"]["_classname"] == search_type and instance["location"] == search_room:
                total_power_consumption += call(instance, "get_power_consumption")
        return f"The total power consumption of Devices of type {search_type} and that are located in {search_room} is {total_power_consumption}"
    # If only search_type
    elif search_type is not None:
        for instance in all_devices:
            if instance["_class"]["_classname"] == search_type:
                total_power_consumption += call(instance, "get_power_consumption")
        return f"The total power consumption of Devices of type {search_type} is {total_power_consumption}"
    # If only search_room is set
    elif search_room is not None:
        for instance in all_devices:
            if instance["location"] == search_room:
                total_power_consumption += call(instance, "get_power_consumption")
        return f"The total power consumption of Devices that are located in {search_room} is {total_power_consumption}"
    # If there are no restrictions
    else:
        for instance in all_devices:
            total_power_consumption += call(instance, "get_power_consumption")
        return f"The total power consumption of all Devices is {total_power_consumption}"

def get_all_device_descriptions(obj:object, search_type=None, search_room=None) -> str:
    """
    Returns the description of all devices using the describe device() methods from the Device subclasses.
    
    Args:
        search_type (str, optional): If set to a certain device, 
            the calculation of the power consumption and description is based only on those types of devices. 
            Defaults to None.
        search_room (str, optional): If set to a certain location, 
            the calculation of the power consumption and description is based only on devices in that location. 
            Defaults to None.
    """
    all_descriptions = f"Here you can find all the descriptions of the instantiated devices:\n"

    # If both search type and search room are defined
    if search_type is not None and search_room is not None:
        all_descriptions += f"The devices are of type {search_type} and are located in {search_room}\n"
        for instance in all_devices:
            if instance["_class"]["_classname"] == search_type and instance["location"] == search_room:
                all_descriptions += call(instance, "describe_device") + "\n"
        return all_descriptions

    # If only search_type
    elif search_type is not None:
        all_descriptions += f"The devices are of type {search_type}\n"
        for instance in all_devices:
            if instance["_class"]["_classname"] == search_type:
                all_descriptions += call(instance, "describe_device") + "\n"
        return all_descriptions

    # If only search_room is set
    elif search_room is not None:
        all_descriptions += f"The devices are located in {search_room}\n"
        for instance in all_devices:
            if instance["location"] == search_room:
                all_descriptions += call(instance, "describe_device") + "\n"
        return all_descriptions

    # If there are no restrictions
    else:
        for instance in all_devices:
            all_descriptions += call(instance, "describe_device") + "\n"
        return all_descriptions
    
def get_all_connected_devices(obj:object, ip=None) -> str:
    """
    Provided with a specific IP (e.g. "10.10.10.4"), the object
    should get the power consumption and description of all devices only for objects that are connected to
    that specific address.
    If ip is not set to anything, then it just returns all devices currently connected to any address.
    """
    total_power = 0
    all_descriptions = f"Here you can find all the descriptions and total power consumption of the instantiated devices:\n"
    
    # If ip is defined
    if ip is not None:
        all_descriptions += f"The devices are all connected to the IP {ip}\n"
        for instance in all_devices:
            if instance["_class"]["_classname"] != 'Light':
                if instance["connected"] is True and instance["ip"] == ip and instance["status"] == "on":
                    total_power += call(instance, "get_power_consumption")
                    all_descriptions += call(instance, "describe_device") + "\n"
            
        all_descriptions += f"The total power consumption of connected Devices is {total_power}"
        return all_descriptions
    
    # If ip is not defined
    else:
        all_descriptions += f"The devices are all connected to the IP {ip}\n"
        for instance in all_devices:
            if instance["_class"]["_classname"] != 'Light':
                if instance["connected"] is True and instance["status"] == "on":
                    total_power += call(instance, "get_power_consumption")
                    all_descriptions += call(instance, "describe_device") + "\n"
        
        all_descriptions += f"The total power consumption of connected Devices is {total_power}"
        return all_descriptions

## Class definition
def smarthouse_new() -> object:
    """
    This function creates a new instance of SmartHouseManagement

    Returns:
        object: returns the instantiated object.
    """

    return {
        "_class": SmartHouseManagement
    }

# Here the class SmartHouseManagement is defined as a dictionary (its methods, constructor and parent classes)
SmartHouseManagement = {
    "calculate_total_power_consumption": calculate_total_power_consumption,
    "get_all_device_descriptions": get_all_device_descriptions,
    "get_all_connected_devices": get_all_connected_devices,
    "_classname": "SmartHouseManagement",
    "_parent": None,
    "_new": smarthouse_new
}

# Every action is under this condition, so when importing this module to another script, these actions do not get computed
if __name__ == '__main__':
    ######## Instantiate classes #########
    living_room_camera = make(Camera, "New RGB Camera", "Living Room", 500, "on", 8)
    bedroom_camera = make(Camera, "New RGB Camera", "Bedroom", 500, "on", 8)
    bathroom_thermostat = make(Thermostat, "Towel Thermostat", "Bathroom", 1200, "on", 18, 24)
    bedroom_light = make(Light, "Bedtable Light", "Bedroom", 300, "off", 70)


    ###### Call class methods:

    # Camera methods
    print("---- Camera Methods -----")
    print(call(living_room_camera, "describe_device"))
    print(call(living_room_camera, "get_power_consumption"))
    print(call(living_room_camera, "toggle_status"))
    print(call(living_room_camera, "is_connected"))
    print(call(living_room_camera, "connect", "111.207.190.90"))
    print(call(living_room_camera, "get_power_consumption"))
    print(call(living_room_camera, "is_connected"))
    print(call(living_room_camera, "toggle_status"))
    print(call(living_room_camera, "get_power_consumption"))
    print("\nCamera Bedroom -----")
    print(call(bedroom_camera, "connect", "111.207.185.80"))
    print(call(bedroom_camera, "get_power_consumption"))
    print(living_room_camera["status"])
    # Thermostat methods
    print("---- Thermostat Methods -----")
    print(call(bathroom_thermostat, "get_power_consumption"))
    print(call(bathroom_thermostat, "describe_device"))
    print(call(bathroom_thermostat, "is_connected"))
    print(call(bathroom_thermostat, "toggle_status"))
    print(call(bathroom_thermostat, "describe_device"))
    print(call(bathroom_thermostat, "toggle_status"))
    print(call(bathroom_thermostat, "get_power_consumption"))
    # Camera methods
    print("---- Light Methods -----")
    print(call(bedroom_light, "describe_device"))
    print(call(bedroom_light, "get_power_consumption"))
    print(call(bedroom_light, "toggle_status"))
    print(call(bedroom_light, "describe_device"))
    print(call(bedroom_light, "get_power_consumption"))
    print(call(bedroom_light, "toggle_status"))



    ######## Instantiate SmartHouseManagement class #########
    smart_house = make(SmartHouseManagement)

    ###### Call class methods:
    print("------------- SmartHouseManagement -------------")


    # Vanilla
    print("------------- SmartHouseManagement Vanilla -------------")
    print(call(smart_house, "calculate_total_power_consumption"))
    print(call(smart_house, "get_all_device_descriptions"))

    # Type specific
    print("------------- SmartHouseManagement Type -------------")
    print(call(smart_house, "calculate_total_power_consumption", search_type="Camera"))
    print("\n")
    print(call(smart_house, "get_all_device_descriptions", search_type="Camera"))

    # Room specific
    print("------------- SmartHouseManagement Room -------------")
    print(call(smart_house, "calculate_total_power_consumption", search_room="Bedroom"))
    print("\n")
    print(call(smart_house, "get_all_device_descriptions", search_room="Bedroom"))

    # Room and type specific
    print("------------- SmartHouseManagement Type + Room -------------")
    print(call(smart_house, "calculate_total_power_consumption", search_room="Bedroom", search_type="Camera"))
    print("\n")
    print(call(smart_house, "get_all_device_descriptions", search_room="Bedroom", search_type="Camera"))

    print("------------- SmartHouseManagement IP -------------")
    print(call(smart_house, "get_all_connected_devices"))
    print("\n")

    print(call(smart_house, "get_all_connected_devices", "111.207.185.80"))


