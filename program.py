import csv

def load_events(csv_path):
    with open(csv_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        return [tuple(row) for row in reader]