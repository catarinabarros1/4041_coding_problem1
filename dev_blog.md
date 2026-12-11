
**December 5th 2026:**
- An event is a tuple containing the event's name, cost in dollars, attendance and a flag indicating if it is cultural or not.  Tuples are built from each line of the input csv and stored in a list.

**December 11th 2026, early afternoon:**
- Renamed the file to knapsack. 
- Decided to change each event to be a dictionary for more intuitive lookups. Also realized I was not converting the values to their appropriate types earlier. 
- Added docstrings.
- In this session, I implemented a plain knapsack, without the cultural event rule. That means the function below only returns one table for now.
- Wrote build_tables which by now returns the matrix with the subproblem solutions. Each part of the table means:
    Row i = "pretend only the first i events on the list exist." 
    Column b = "pretend you have b hundred dollars."
    The number in a cell = the most people you could get under the above pretend conditions.
- By dividing the budget and costs by 100 (since they are all multiples of a 100), I could "manually" check correctness. I ran the following tests:
    - a budget of a 100 gives 15
    - 500 gives 75
    - 1000 gives 105
    - 2000 gives 165 
- Next step: implement the cultural rule