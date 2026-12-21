from pathlib import Path

def load_data(path=Path(__file__).parent.parent /'data'/ 'bakery.csv'):
    
    rows = []
    
    with open(path, 'r', encoding='utf-8') as f:
        
        head = f.readline().strip().split(',')

        int_cols = {
            "Customer_Age", "Year", "Month", "Day", "Hour",
            "Shelf_Life_Days", "Units_Produced", "Units_Sold",
            "Unsold_Units", "Stock_Available", "Quantity"
            }

        float_cols = {
            "Temperature", "Unit_Price", "Cost_Price",
            "Discount_Percentage", "Selling_Price", "Total_Bill",
            "Waste_Pct", "Profit", "Customer_Rating"
            }

        
        for line in f:
            line = line.strip()
            if line == '':
                continue
            line = line.split(',')

            if len(line) != len(head):
                continue

            row = {}

            for name, value in zip(head, line):
                if name in int_cols:
                    try:
                        value = int(value)
                    except ValueError:
                        value = 0
                else:
                    if name in float_cols:
                        try:
                            value = float(value)
                        except ValueError:
                            value = 0.0
                    else:
                        value = value
                        
                row[name] = value
            rows.append(row)

    return rows, head

if __name__ == "__main__":
    load_data()
    
#path=Path(__file__).parent.parent / 'short.csv'

#rows, head = load_data()

#print('lines: ', len(rows))
#print('colons: ', len(head))
#print(rows[0])
