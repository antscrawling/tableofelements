import duckdb

def initialize_database():
    print("Hello from tableofelements!")
    # create a duckdb database in file
    # where the file contains the 
    # periodic table of elements
    # and it's details.
    # system will ask an element, and what to add to it
    # asking how many atoms of that element to add to the
    # other element, and what is the result 
    # of the combination of those two elements.
    # example  2 hyddrogen + 1 oxygen = 1 water
    import duckdb
    conn = duckdb.connect('elements.db')
    conn.execute('''
    CREATE TABLE IF NOT EXISTS elements (
        id INTEGER PRIMARY KEY,
        name TEXT,
        symbol TEXT,
        atomic_number INTEGER,
        atomic_weight REAL
    )''')
    conn.execute('''
    CREATE SEQUENCE IF NOT EXISTS compounds_id_seq START 1;
    ''')
    conn.execute('''
    CREATE TABLE IF NOT EXISTS compounds (
        id INTEGER PRIMARY KEY DEFAULT nextval('compounds_id_seq'),
        name TEXT,
        formula TEXT
    )''')
    conn.execute('''
    CREATE SEQUENCE IF NOT EXISTS reactions_id_seq START 1;
    ''')
    conn.execute('''
    CREATE TABLE IF NOT EXISTS reactions (
        id INTEGER PRIMARY KEY DEFAULT nextval('reactions_id_seq'),
        element1_id INTEGER,        
        element2_id INTEGER,    
        compound_id INTEGER,
        quantity1 INTEGER,
        quantity2 INTEGER,
        FOREIGN KEY (element1_id) REFERENCES elements(id),
        FOREIGN KEY (element2_id) REFERENCES elements(id),
        FOREIGN KEY (compound_id) REFERENCES compounds(id)
    )''')
    # Insert all elements into the elements table
    elements = [
    (1, 'Hydrogen', 'H', 1, 1.008),
    (2, 'Helium', 'He', 2, 4.0026),
    (3, 'Lithium', 'Li', 3, 6.94),
    (4, 'Beryllium', 'Be', 4, 9.0122),
    (5, 'Boron', 'B', 5, 10.81),
    (6, 'Carbon', 'C', 6, 12.011),
    (7, 'Nitrogen', 'N', 7, 14.007),
    (8, 'Oxygen', 'O', 8, 15.999),
    (9, 'Fluorine', 'F', 9, 18.998),
    (10, 'Neon', 'Ne', 10, 20.180),
    (11, 'Sodium', 'Na', 11, 22.990),
    (12, 'Magnesium', 'Mg', 12, 24.305),
    (13, 'Aluminum', 'Al', 13, 26.982),
    (14, 'Silicon', 'Si', 14, 28.085),
    (15, 'Phosphorus', 'P', 15, 30.974),
    (16, 'Sulfur', 'S', 16, 32.06),
    (17, 'Chlorine', 'Cl', 17, 35.45),
    (18, 'Argon', 'Ar', 18, 39.948),
    (19, 'Potassium', 'K', 19, 39.098),
    (20, 'Calcium', 'Ca', 20, 40.078),
    (21, 'Scandium', 'Sc', 21, 44.956),
    (22, 'Titanium', 'Ti', 22, 47.867),
    (23, 'Vanadium', 'V', 23, 50.942),
    (24, 'Chromium', 'Cr', 24, 51.996),
    (25, 'Manganese', 'Mn', 25, 54.938),
    (26, 'Iron', 'Fe', 26, 55.845),
    (27, 'Cobalt', 'Co', 27, 58.933),
    (28, 'Nickel', 'Ni', 28, 58.693),
    (29, 'Copper', 'Cu', 29, 63.546),
    (30, 'Zinc', 'Zn', 30, 65.38),
    (31, 'Gallium', 'Ga', 31, 69.723),
    (32, 'Germanium', 'Ge', 32, 72.630),
    (33, 'Arsenic', 'As', 33, 74.922),
    (34, 'Selenium', 'Se', 34, 78.971),
    (35, 'Bromine', 'Br', 35, 79.904),
    (36, 'Krypton', 'Kr', 36, 83.798),
    (37, 'Rubidium', 'Rb', 37, 85.468),
    (38, 'Strontium', 'Sr', 38, 87.62),
    (39, 'Yttrium', 'Y', 39, 88.906),
    (40, 'Zirconium', 'Zr', 40, 91.224),
    (41, 'Niobium', 'Nb', 41, 92.906),
    (42, 'Molybdenum', 'Mo', 42, 95.95),
    (43, 'Technetium', 'Tc', 43, 98),
    (44, 'Ruthenium', 'Ru', 44, 101.07),
    (45, 'Rhodium', 'Rh', 45, 102.91),
    (46, 'Palladium', 'Pd', 46, 106.42),
    (47, 'Silver', 'Ag', 47, 107.87),
    (48, 'Cadmium', 'Cd', 48, 112.41),
    (49, 'Indium', 'In', 49, 114.82),
    (50, 'Tin', 'Sn', 50, 118.71),
    (51, 'Antimony', 'Sb', 51, 121.76),
    (52, 'Tellurium', 'Te', 52, 127.60),
    (53, 'Iodine', 'I', 53, 126.90),
    (54, 'Xenon', 'Xe', 54, 131.29),
    (55, 'Cesium', 'Cs', 55, 132.91),
    (56, 'Barium', 'Ba', 56, 137.33),
    (57, 'Lanthanum', 'La', 57, 138.91),
    (58, 'Cerium', 'Ce', 58, 140.12),
    (59, 'Praseodymium', 'Pr', 59, 140.91),
    (60, 'Neodymium', 'Nd', 60, 144.24),
    (61, 'Promethium', 'Pm', 61, 145),
    (62, 'Samarium', 'Sm', 62, 150.36),
    (63, 'Europium', 'Eu', 63, 151.96),
    (64, 'Gadolinium', 'Gd', 64, 157.25),
    (65, 'Terbium', 'Tb', 65, 158.93),
    (66, 'Dysprosium', 'Dy', 66, 162.50),
    (67, 'Holmium', 'Ho', 67, 164.93),
    (68, 'Erbium', 'Er', 68, 167.26),
    (69, 'Thulium', 'Tm', 69, 168.93),
    (70, 'Ytterbium', 'Yb', 70, 173.05),
    (71, 'Lutetium', 'Lu', 71, 174.97),
    (72, 'Hafnium', 'Hf', 72, 178.49),
    (73, 'Tantalum', 'Ta', 73, 180.95),
    (74, 'Tungsten', 'W', 74, 183.84),
    (75, 'Rhenium', 'Re', 75, 186.21),
    (76, 'Osmium', 'Os', 76, 190.23),
    (77, 'Iridium', 'Ir', 77, 192.22),
    (78, 'Platinum', 'Pt', 78, 195.08),
    (79, 'Gold', 'Au', 79, 196.97),
    (80, 'Mercury', 'Hg', 80, 200.59),
    (81, 'Thallium', 'Tl', 81, 204.38),
    (82, 'Lead', 'Pb', 82, 207.2),
    (83, 'Bismuth', 'Bi', 83, 208.98),
    (84, 'Polonium', 'Po', 84, 209),
    (85, 'Astatine', 'At', 85, 210),
    (86, 'Radon', 'Rn', 86, 222),
    (87, 'Francium', 'Fr', 87, 223),
    (88, 'Radium', 'Ra', 88, 226),
    (89, 'Actinium', 'Ac', 89, 227),
    (90, 'Thorium', 'Th', 90, 232.04),
    (91, 'Protactinium', 'Pa', 91, 231.04),
    (92, 'Uranium', 'U', 92, 238.03),
    (93, 'Neptunium', 'Np', 93, 237),
    (94, 'Plutonium', 'Pu', 94, 244),
    (95, 'Americium', 'Am', 95, 243),
    (96, 'Curium', 'Cm', 96, 247),
    (97, 'Berkelium', 'Bk', 97, 247),
    (98, 'Californium', 'Cf', 98, 251),
    (99, 'Einsteinium', 'Es', 99, 252),
    (100, 'Fermium', 'Fm', 100, 257),
    (101, 'Mendelevium', 'Md', 101, 258),
    (102, 'Nobelium', 'No', 102, 259),
    (103, 'Lawrencium', 'Lr', 103, 266),
    (104, 'Rutherfordium', 'Rf', 104, 267),
    (105, 'Dubnium', 'Db', 105, 268),
    (106, 'Seaborgium', 'Sg', 106, 269),
    (107, 'Bohrium', 'Bh', 107, 270),
    (108, 'Hassium', 'Hs', 108, 270),
    (109, 'Meitnerium', 'Mt', 109, 278),
    (110, 'Darmstadtium', 'Ds', 110, 281),
    (111, 'Roentgenium', 'Rg', 111, 282),
    (112, 'Copernicium', 'Cn', 112, 285),
    (113, 'Nihonium', 'Nh', 113, 286),
    (114, 'Flerovium', 'Fl', 114, 289),
    (115, 'Moscovium', 'Mc', 115, 290),
    (116, 'Livermorium', 'Lv', 116, 293),
    (117, 'Tennessine', 'Ts', 117, 294),
    (118, 'Oganesson', 'Og', 118, 294)
]
        
    conn.executemany('INSERT OR IGNORE INTO elements VALUES (?, ?, ?, ?, ?)', elements)
    conn.commit()
    print("Database and tables created, elements inserted.")
    conn.close()

def get_the_symbos():
    return [
        'H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne',
        'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca',
        'Sc', 'Ti', 'V', 'Cr', 'Mn', 'Fe', 'Co', 'Ni', 'Cu', 'Zn',
        'Ga', 'Ge', 'As', 'Se', 'Br', 'Kr', 'Rb', 'Sr', 'Y', 'Zr',
        'Nb', 'Mo', 'Tc', 'Ru', 'Rh', 'Pd', 'Ag', 'Cd', 'In', 'Sn',
        'Sb', 'Te', 'I', 'Xe', 'Cs', 'Ba', 'La', 'Ce', 'Pr', 'Nd',
        'Pm', 'Sm', 'Eu', 'Gd', 'Tb', 'Dy', 'Ho', 'Er', 'Tm', 'Yb',
        'Lu', 'Hf', 'Ta', 'W',  'Re','Os','Ir','Pt','Au','Hg',
        'Tl','Pb','Bi','Po','At','Rn','Fr','Ra','Ac','Th',
        'Pa','U','Np','Pu','Am','Cm','Bk','Cf','Es','Fm',
        'Md','No','Lr','Rf','Db','Sg','Bh','Hs','Mt','Ds',
        'Rg','Cn','Nh','Fl','Mc','Lv','Ts','Og'
    ]   
    
       
def inquire_element():
    for element in get_the_symbos():
        print(element, end=' ')
    print()
    element = input("Enter the name or symbol of the element: ")
    #get the details from the database
    conn = duckdb.connect('elements.db')
    query = "SELECT * FROM elements WHERE name = ? OR symbol = ?"
    result = conn.execute(query, (element, element)).fetchall()
    if result:
        for row in result:
            print(f"ID: {row[0]}, Name: {row[1]}, Symbol: {row[2]}, Atomic Number: {row[3]}, Atomic Weight: {row[4]}")
    else:
        print("Element not found.")
    conn.close()    

def get_common_compounds():
    """Return a dictionary of common compounds with their formulas and names."""
    return {
        # Water and related
        ('H', 'O', 2, 1): ('Water', 'H2O'),
        ('H', 'O', 1, 2): ('Hydrogen Peroxide', 'H2O2'),
        
        # Carbon compounds
        ('C', 'O', 1, 2): ('Carbon Dioxide', 'CO2'),
        ('C', 'O', 1, 1): ('Carbon Monoxide', 'CO'),
        ('C', 'H', 1, 4): ('Methane', 'CH4'),
        ('C', 'H', 2, 6): ('Ethane', 'C2H6'),
        ('C', 'H', 2, 4): ('Ethylene', 'C2H4'),
        ('C', 'H', 2, 2): ('Acetylene', 'C2H2'),
        
        # Salts and ionic compounds
        ('Na', 'Cl', 1, 1): ('Sodium Chloride (Table Salt)', 'NaCl'),
        ('Ca', 'Cl', 1, 2): ('Calcium Chloride', 'CaCl2'),
        ('Mg', 'O', 1, 1): ('Magnesium Oxide', 'MgO'),
        ('Ca', 'O', 1, 1): ('Calcium Oxide (Quicklime)', 'CaO'),
        ('Na', 'O', 2, 1): ('Sodium Oxide', 'Na2O'),
        ('K', 'Cl', 1, 1): ('Potassium Chloride', 'KCl'),
        
        # Acids and bases
        ('H', 'Cl', 1, 1): ('Hydrochloric Acid', 'HCl'),
        ('H', 'S', 2, 1): ('Hydrogen Sulfide', 'H2S'),
        ('N', 'H', 1, 3): ('Ammonia', 'NH3'),
        
        # Sulfur compounds
        ('S', 'O', 1, 2): ('Sulfur Dioxide', 'SO2'),
        ('S', 'O', 1, 3): ('Sulfur Trioxide', 'SO3'),
        
        # Nitrogen compounds
        ('N', 'O', 1, 1): ('Nitric Oxide', 'NO'),
        ('N', 'O', 1, 2): ('Nitrogen Dioxide', 'NO2'),
        ('N', 'O', 2, 1): ('Nitrous Oxide (Laughing Gas)', 'N2O'),
        ('N', 'O', 2, 5): ('Dinitrogen Pentoxide', 'N2O5'),
        
        # Silicon compounds
        ('Si', 'O', 1, 2): ('Silicon Dioxide (Quartz)', 'SiO2'),
        ('Si', 'H', 1, 4): ('Silane', 'SiH4'),
        
        # Aluminum compounds
        ('Al', 'O', 2, 3): ('Aluminum Oxide', 'Al2O3'),
        ('Al', 'Cl', 1, 3): ('Aluminum Chloride', 'AlCl3'),
        
        # Iron compounds
        ('Fe', 'O', 2, 3): ('Iron(III) Oxide (Rust)', 'Fe2O3'),
        ('Fe', 'O', 1, 1): ('Iron(II) Oxide', 'FeO'),
        ('Fe', 'S', 1, 1): ('Iron Sulfide', 'FeS'),
        
        # Copper compounds
        ('Cu', 'O', 2, 1): ('Copper(I) Oxide', 'Cu2O'),
        ('Cu', 'O', 1, 1): ('Copper(II) Oxide', 'CuO'),
        
        # Zinc compounds
        ('Zn', 'O', 1, 1): ('Zinc Oxide', 'ZnO'),
        ('Zn', 'S', 1, 1): ('Zinc Sulfide', 'ZnS'),
    }

def lookup_compound(element1_symbol, element2_symbol, quantity1, quantity2):
    """Look up a compound in the common compounds database."""
    compounds = get_common_compounds()
    
    # Try both orders of elements
    key1 = (element1_symbol, element2_symbol, quantity1, quantity2)
    key2 = (element2_symbol, element1_symbol, quantity2, quantity1)
    
    if key1 in compounds:
        return compounds[key1]
    elif key2 in compounds:
        return compounds[key2]
    else:
        return None

def add_compound(element1_id, element2_id, compound_name, compound_formula, quantity1, quantity2):
    conn = duckdb.connect('elements.db')
    # Insert compound and get the generated ID
    conn.execute('INSERT INTO compounds (name, formula) VALUES (?, ?)', (compound_name, compound_formula))
    compound_id = conn.execute('SELECT currval(\'compounds_id_seq\')').fetchone()[0]
    # Insert reaction
    conn.execute('''
        INSERT INTO reactions (element1_id, element2_id, compound_id, quantity1, quantity2)
        VALUES (?, ?, ?, ?, ?)
    ''', (element1_id, element2_id, compound_id, quantity1, quantity2))
    conn.commit()
    conn.close()
    
def ask_what_to_add():
    element1 = input("Enter the symbol of the first element to add: ")
    element2 = input("Enter the symbol of the second element to add: ")
    quantity1 = int(input(f"How many atoms of {element1} to add? "))
    quantity2 = int(input(f"How many atoms of {element2} to add? "))
   #compound_name = input("Enter the name of the resulting compound: ")
   #compound_formula = input("Enter the formula of the resulting compound: ")
    # get element ids



 # determine the result
    conn = duckdb.connect('elements.db')
    element1_id = conn.execute('SELECT id FROM elements WHERE symbol = ?', (element1,)).fetchone()[0]
    element2_id = conn.execute('SELECT id FROM elements WHERE symbol = ?', (element2,)).fetchone()[0]
    conn.close()
    # Look up the compound in our database
    compound_info = lookup_compound(element1, element2, quantity1, quantity2)
    
    if compound_info:
        compound_name, compound_formula = compound_info
        print(f"✓ Recognized compound: {compound_name}")
    else:
        # Create a generic compound name and formula
        compound_name = f"Compound of {quantity1} {element1} and {quantity2} {element2}"
        compound_formula = f"{element1}{quantity1}{element2}{quantity2}"
        print(f"⚗️  Unknown compound - storing as generic compound")
    
    add_compound(element1_id, element2_id, compound_name, compound_formula, quantity1, quantity2)
    print(f"Added reaction: {quantity1} {element1} + {quantity2} {element2} -> {compound_name} ({compound_formula})")

 
   
def list_known_compounds():
    """Display all known compounds in the database."""
    compounds = get_common_compounds()
    print("\n=== Known Compounds Database ===")
    print(f"Total compounds: {len(compounds)}")
    print("\nCommon Compounds:")
    
    # Group by category
    categories = {
        'Water & Hydrogen': ['Water', 'Hydrogen Peroxide', 'Hydrogen Sulfide', 'Hydrochloric Acid'],
        'Carbon Compounds': ['Carbon Dioxide', 'Carbon Monoxide', 'Methane', 'Ethane', 'Ethylene', 'Acetylene'],
        'Salts': ['Sodium Chloride', 'Calcium Chloride', 'Potassium Chloride'],
        'Oxides': ['Magnesium Oxide', 'Calcium Oxide', 'Sodium Oxide', 'Silicon Dioxide', 'Aluminum Oxide'],
        'Metal Compounds': ['Iron(III) Oxide', 'Copper(II) Oxide', 'Zinc Oxide']
    }
    
    for category, compound_names in categories.items():
        print(f"\n{category}:")
        for element_combo, (name, formula) in compounds.items():
            if any(target in name for target in compound_names):
                e1, e2, q1, q2 = element_combo
                print(f"  {q1} {e1} + {q2} {e2} = {name} ({formula})")
    
    print("\n" + "="*50)

def main():
   initialize_database()
   
   while True:
       print("\n=== Table of Elements - Compound Creator ===")
       print("1. Create a compound from elements")
       print("2. Look up an element")
       print("3. View known compounds database")
       print("4. Exit")
       
       choice = input("\nEnter your choice (1-4): ").strip()
       
       if choice == '1':
           ask_what_to_add()
       elif choice == '2':
           inquire_element()
       elif choice == '3':
           list_known_compounds()
       elif choice == '4':
           print("Thank you for using Table of Elements!")
           break
       else:
           print("Invalid choice. Please enter 1, 2, 3, or 4.")
        
    

if __name__ == "__main__":
    main()
  
