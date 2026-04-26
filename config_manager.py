import json

with open("settings.config") as settings: 
    configuration = json.load(settings)

def read(key):
    """
    Input: Key to be read out
    """
    
    return configuration[key]

def write(value):
    """
    Non-functional
    """
    with open("settings.config", 'w') as f1:
        print(f1.write(value))

# function test         
# print(read("Klasse"))