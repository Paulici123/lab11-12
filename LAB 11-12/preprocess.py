import csv

def create_clean_data():
    col_mapping = {
        'Species': 'species',
        'Flipper Length (mm)': 'flipper_length_mm',
        'Culmen Length (mm)': 'culmen_length_mm',
        'Culmen Depth (mm)': 'culmen_depth_mm',
        'Body Mass (g)': 'body_mass_g',
        'Island': 'island',
        'Sex': 'sex'
    }
    
    
    input_filename = 'penguins.csv'
    output_filename = 'penguins_data.csv'
    
    try:
        with open(input_filename, 'r', encoding='utf-8') as f_in, \
             open(output_filename, 'w', newline='', encoding='utf-8') as f_out:
            
            reader = csv.DictReader(f_in)
            writer = csv.DictWriter(f_out, fieldnames=col_mapping.values())
            writer.writeheader()
            
            count = 0
            for row in reader:
                clean_row = {}
                is_valid = True
                
                for original_col, new_col in col_mapping.items():
                    value = row.get(original_col, '').strip()
                    
                    if not value or value == '.' or value.lower() == 'na':
                        is_valid = False
                        break
                    
                    clean_row[new_col] = value
                
                if is_valid:
                    writer.writerow(clean_row)
                    count += 1
            
            print(f"Successfully created '{output_filename}' with {count} rows.")
            
    except FileNotFoundError:
        print(f"Error: Could not find '{input_filename}'. Make sure it is in the same directory.")

if __name__ == "__main__":
    create_clean_data()