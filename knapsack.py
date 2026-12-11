import csv
import sys
import math

def load_events(csv_path):
    """Load the events from csv.

        Args:
        csv_path: string with the file path to read from

        Returns:
        list containing each event as a dictionary

        Runtime: O(n).
    """
    with open(csv_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        events =[]
        for row in reader:
            if (row["cultural"] == "yes"):
                row["cultural"] = True
            else:
                row["cultural"] = False

            row["cost"]=int(row["cost"])// 100 # for simplicity since costs are all multiples of 100, helpful for debugging
            row["attendance"]=int(row["attendance"])
            events.append(row)
    return events
            


def build_tables(events, budget):
    """Fill the knapsack DP tables.

        Args:
        events: list of events as dictionaries
        budget: int, whole hundreds of dollars

        Returns: matrix of subproblem solutions, where the bottom right cell is the overall solutions

        Runtime: O(n * budget) time and space, where n is the number of events.
    """
    n = len(events)
    table = []
    for _ in range(n+1): #create n+1 rows
        row = []
        for _ in range(budget+1): #fill each row with budget+1 zeroes, row 0 staying all zeroes is the base case
            row.append(0)
        table.append(row)

    for i in range(1, n + 1):
        cost = events[i-1]["cost"]
       
        attendance = events[i-1]["attendance"]
        for b in range(budget +1):
          
            reject = table[i-1][b]
           
            if cost <= b:
                accept = table[i-1][b-cost] + attendance
              
                table[i][b] = max(accept, reject)
            else:
                 table[i][b] = reject
    return table





if __name__ == "__main__":
    csv_path = sys.argv[1]
    budget = int(sys.argv[2])//100 # for simplicity since budgets are a multiple of 100
    events = load_events(csv_path)
    table = build_tables(events, budget)
    print(table[-1][-1])
