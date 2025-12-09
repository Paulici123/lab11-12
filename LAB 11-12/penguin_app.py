import os
import csv
import sys


SCHEMA = {
    'species': str,
    'flipper_length_mm': float,
    'culmen_length_mm': float,
    'culmen_depth_mm': float,
    'body_mass_g': float,
    'island': str,
    'sex': str
}

class PenguinError(Exception):
    """Custom exception class for application errors."""
    pass

class PenguinApp:
    def __init__(self):
        self.data = []
        self.current_file = None
        self.data_dir = "."

    def start(self):
        """Main loop of the application."""
        print("Type 'help' for a list of commands.")
        
        while True:
            try:
                user_input = input("> ").strip()
                if not user_input:
                    continue
                
                parts = user_input.split()
                command = parts[0].lower()
                args = parts[1:]
                
                if command == "quit":
                    break
                elif command == "help":
                    self.print_help()
                elif command == "print" and len(args) > 0 and args[0] == "available_data":
                    self.print_available_data()
                elif command == "load":
                    if not args:
                        print("Error: Please specify a filename.")
                    else:
                        self.load_data(args[0])
                elif command == "filter":
                    if len(args) < 2:
                        print("Error: Usage: filter <attribute> <value>")
                    else:
                        self.filter_data(args[0], args[1])
                elif command == "describe":
                    if not args:
                        print("Error: Usage: describe <attribute>")
                    else:
                        self.describe_attribute(args[0])
                elif command == "unique":
                    if not args:
                        print("Error: Usage: unique <attribute>")
                    else:
                        self.unique_values(args[0])
                else:
                    print("Unknown command.")
                    
            except PenguinError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

    def print_help(self):
        print("\nAvailable commands:")
        print("  print available_data       - List CSV files in current directory")
        print("  load <filename>            - Load data from a CSV file")
        print("  filter <attr> <val>        - Filter data (> for numbers, == for strings)")
        print("  describe <attr>            - Show min, max, mean for numeric attributes")
        print("  unique <attr>              - Show unique values and counts")
        print("  quit                       - Exit the application")
        print()

    def print_available_data(self):
        print("Available data files:")
        for f in os.listdir(self.data_dir):
            if f.endswith(".csv"):
                print(f" - {f}")

    def load_data(self, filename):
        filepath = os.path.join(self.data_dir, filename)
        if not os.path.exists(filepath):
            raise PenguinError(f"File '{filename}' not found.")
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.data = list(reader)
                self.current_file = filename
                print(f"Loaded {len(self.data)} rows.")
        except Exception as e:
            raise PenguinError(f"Failed to read file: {e}")

    def filter_data(self, attribute, value):
        """
        Filters data based on a specific attribute and value.
        
        Time Complexity: O(N) - where N is the total number of penguins (rows). 
                         We iterate through the list once.
        Space Complexity: O(N) - in the worst case (all items match), we create a 
                          new list containing all N elements.
        """
        if not self.data:
            raise PenguinError("No data loaded. Use 'load <filename>' first.")
        
        if attribute not in SCHEMA:
            print("The specified column does not exist.")
            return

        target_type = SCHEMA[attribute]
        
       
        try:
            if target_type == float:
                typed_value = float(value)
            else:
                typed_value = value
        except ValueError:
            print("For comparison of numeric attributes, a numeric value must be specified.")
            return

        
        filtered_result = []
        for row in self.data:
            try:
                row_val = target_type(row[attribute])
                if target_type == float:
                    if row_val > typed_value:
                        filtered_result.append(row)
                else:
                    if row_val == typed_value:
                        filtered_result.append(row)
            except ValueError:
                continue

        print(f"The number of penguins that meets the criteria: {len(filtered_result)}")
        
        
        save = input("Do you want to save this data to a new file? (y/n) ").strip().lower()
        if save in ['y', 'yes']:
            filename = input("Please give the filename: ").strip()
            if not filename.endswith('.csv'):
                filename += '.csv'
            self._save_to_file(filtered_result, filename)

    def _save_to_file(self, data, filename):
        if not data:
            print("No data to save.")
            return
        try:
            fieldnames = data[0].keys()
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            print(f"The data was saved to file: {filename}")
        except IOError as e:
            print(f"Error saving file: {e}")

    def describe_attribute(self, attribute):
        """
        Computes statistics for a numeric attribute.
        
        Time Complexity: O(N) - Iterates through the data once.
        Space Complexity: O(1) - Uses a fixed number of variables (count, sum, min, max)
                          regardless of dataset size.
        """
        if not self.data:
            raise PenguinError("No data loaded.")
        if attribute not in SCHEMA:
            print("The specified column does not exist.")
            return
        if SCHEMA[attribute] != float:
            print("Error: Attribute is non-numeric.")
            return
        
        values = []
        for row in self.data:
            try:
                values.append(float(row[attribute]))
            except ValueError:
                continue
        
        if not values:
            print("No valid data for this attribute.")
            return
            
        print(f"{attribute}: min={min(values)} max={max(values)} mean={sum(values)/len(values):.1f}")

    def unique_values(self, attribute):
        """
        Lists unique values and their counts for an attribute.
        
        Time Complexity: O(N) - Iterates through the data once to count frequencies.
        Space Complexity: O(N)
        """
        if not self.data:
            raise PenguinError("No data loaded.")
        if attribute not in SCHEMA:
            print("The specified column does not exist.")
            return
            
        counts = {}
        for row in self.data:
            val = row[attribute]
            counts[val] = counts.get(val, 0) + 1
            
        for val, count in counts.items():
            print(f"{val}: {count} penguins")

if __name__ == "__main__":
    app = PenguinApp()
    app.start()