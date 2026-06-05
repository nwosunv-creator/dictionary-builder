# Dictionary Generator

This Python script allows users to create a dictionary by entering keys and values separately.

## Features

* Collects keys from user input.
* Collects values from user input.
* Checks that the number of keys matches the number of values.
* Generates and displays a dictionary from the entered data.

## How It Works

1. Enter dictionary keys one at a time.
2. Type `yes` when you are done entering keys.
3. Enter dictionary values one at a time.
4. Type `yes` when you are done entering values.
5. The program verifies that both lists have the same length.
6. If the lengths match, a dictionary is created and displayed.

## Example

```text
fill up key list
enter a key: name
are you through? (yes/no): no

enter a key: age
are you through? (yes/no): yes

fill value list
enter a value: John
are you through? (yes/no): no

enter a value: 25
are you through? (yes/no): yes

generated dict:
{'name': 'John', 'age': '25'}
```

## Run the Script

```bash
python dictionary_generator.py
```

## Requirements

* Python 3.x
