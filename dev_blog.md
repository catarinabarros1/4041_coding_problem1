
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

**December 11th 2026, night:**
- Implemented the cultural event rule. build_tables now builds and returns two tables instead of one:
    none[i][b] = the most people with the first i events and b hundred dollars, without any cultural event.
    has[i][b] = the same, but the plan must have at least one cultural event.
- Base cases: row 0 of none is all zeros, and row 0 of has is negative infinity, since with zero events a cultural event is impossible. Negative infinity plus any attendance stays negative infinity, so max() never picks an impossible plan.
- Split the inner loop on whether the event is cultural:
    - Not cultural: the same accept/reject comparison as before, done separately inside each table.
    - Cultural: none just copies the row above (taking it would add a cultural event), and has can accept it coming from either table, since it might be the first cultural event or an extra one.
- Bugs I had along the way:
    - Computing has_accept in the cultural branch but never storing it in the cell.
    - Missing the cost <= b check in the cultural branch. It silently read from the end of the row, and would give wrong answers with no error.
- Tests with the rule: 100 gives no valid plan (only Study Night fits and it isn't cultural), 500 gives 75, 1000 gives 105, 2000 gives 165. The larger of the two bottom-right cells still matches the numbers from the plain knapsack.
- I wondered if sorting was needed and realized it is not. I am constantly referencing the weighted scheduling example, and, unlike it no events conflict. I tested and realized accepting always goes back to row i-1 and the order doesn't change the final answer.
- Next step: reconstruct which events were chosen.