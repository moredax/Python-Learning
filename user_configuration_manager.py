def add_setting(dictionary,key_value):
    key_value = [(values.lower()) for values in key_value]

    for key in dictionary.keys():
        if key_value[0] == key:
            return(f"Setting '{key}' already exists! Cannot add a new setting with this name.")
    dictionary[key_value[0]] = key_value[1]
    return(f"Setting '{key_value[0]}' added with value '{key_value[1]}' successfully!")

def update_setting(dictionary, key_value):
    key_value = [(values.lower()) for values in key_value]
    for key in dictionary.keys():
        if key_value[0] == key:
            dictionary[key_value[0]] = key_value[1]
            return(f"Setting '{key_value[0]}' updated to '{key_value[1]}' successfully!")
    return(f"Setting '{key_value[0]}' does not exist! Cannot update a non-existing setting.")

def delete_setting(dictionary, key_value):
    key_value = key_value.lower()
    for key in dictionary.keys():
        if key_value == key:
            dictionary.pop(key_value, None)
            return(f"Setting '{key_value}' deleted successfully!")

    return("Setting not found!")

def view_settings(dictionary):
    if not dictionary:
        return("No settings available.")
    message = ("Current User Settings:\n")
    for key, value in dictionary.items():
        message += ( key.capitalize() + ": " + value + '\n')
    return(message)
    

test_settings = {
    'theme': 'dark',
    'notifications': 'enabled',
    'volume': 'high'
}


view_settings({'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'})


