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

        Returns: two matrices of subproblem solutions (none, has). none ignores cultural events,
        has requires at least one. The bottom right cell of has is the overall solution.

        Runtime: O(n * budget) time and space, where n is the number of events.
    """
    n = len(events)
    none = [] # best attendance with no cultural event
    has = [] # best attendance with at least one cultural event
    for _ in range(n+1): #create n+1 rows
        none_row = []
        has_row = []
        for _ in range(budget+1): #budget+1 columns, one per hundred dollars
            none_row.append(0) # row 0 of none: no events, 0 people (base case)
            has_row.append(-math.inf) # row 0 of has: impossible, no events means no cultural event (base case)

        none.append(none_row)
        has.append(has_row)

    for i in range(1, n + 1): # row i = only the first i events exist
        cost = events[i-1]["cost"] # row i is the event at position i-1 in the list
        attendance = events[i-1]["attendance"]
        cultural = events[i-1]["cultural"]
        for b in range(budget +1): # column b = b hundred dollars available

            if not cultural:
                # a non cultural event doesn't change whether the plan has a cultural event,
                # so each table only reads from itself
                has_reject = has[i-1][b] # skip it: same budget, one less event
                none_reject = none[i-1][b]
                if cost <= b: # only accept if it fits in the budget
                    has_accept = has[i-1][b-cost] + attendance # take it: pay its cost, add its people
                    has[i][b] = max(has_accept, has_reject)
                    
                    none_accept = none[i-1][b-cost] + attendance
                    none[i][b] = max(none_accept, none_reject)
                else:
                    has[i][b] = has_reject # too expensive, can only skip
                    none[i][b] = none_reject #The best without cultural events
            else:
                none[i][b] = none[i-1][b] # can't take it here, it would add a cultural event, so only skip
                if cost <= b: # without this check, a negative b-cost would silently read from the end of the row
                    has_reject = has[i-1][b] # skip it: still need a cultural event from earlier rows
                    # Cultural event being accepted:
                    #   - can be the first cultural event (coming from none)
                    #   - can come after another cultural event (coming from has)
                    # either way the plan ends up in has
                    has_accept = max(none[i-1][b-cost], has[i-1][b-cost]) + attendance  
                    has[i][b] = max(has_accept, has_reject)
                else:
                    has[i][b] = has[i-1][b] # too expensive, can only skip
    return none, has


def reconstruct(none, has, events, budget):
    """Reconstruct the solution table.

        Args:
        none: matrix of subproblem solutions with no cultural events.
        has: matrix of subproblem solutions with cultural events.
        events: list of events as dictionaries
        budget: int, whole hundreds of dollars

        Returns: list of chosen events.

        Runtime: O(n) time and extra space, where n is the number of rows in the input matrices (and the number of events)
    """
    i = len(events)
    b = budget
    current_table = has # answer is here
    chosen = []
    while i > 0:
        event_checked = events[i-1] 
        if current_table[i][b] == current_table[i-1][b]: # event was skipped
            i -=1
            continue
        else: # event was taken
            chosen.append(event_checked)
            target = current_table[i][b] - event_checked["attendance"] # number the rest must add up to
            b-= event_checked["cost"] # paid for the event
            # now deciding which table to look in
            if event_checked["cultural"] and none[i-1][b] == target: # first cultural event, rest of the plan has no other
                current_table = none 
            i -=1
    chosen.reverse() # returns none
    return chosen
                
                                                         



if __name__ == "__main__":
    csv_path = sys.argv[1]
    budget = int(sys.argv[2])//100 # for simplicity since budgets are a multiple of 100
    events = load_events(csv_path)
    none, has = build_tables(events, budget)
    if (has[-1][-1] == -math.inf):
        print("No valid solution within the budget and with the cultural rule")
    else:
        solution = reconstruct(none, has, events, budget)
        names = ""
        total_cost = 0
        total_attendance = 0
        for event in solution:
            names += event["name"] + ", "
            total_cost += event["cost"] *100
            total_attendance += event["attendance"]

        print("Events selected:", names[:-2])
        print("Total cost:",total_cost)
        print("Total attendance:",total_attendance)
     


    