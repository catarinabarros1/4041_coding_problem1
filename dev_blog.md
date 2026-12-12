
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



**December 12th 2026, morning:**
- Added the reconstruction function. I wrote the following table by hand to understand how to do it before writing the code. 
- The main bug I had along the way was forgetting that .reverse() returns None and doind return chosen.reverse(), which crashed when I tried to loop over solution.

| Row i | Event | Table | b | Cell vs. cell above | Decision |
| --- | --- | --- | --- | --- | --- |
| 8 | Halloween Party | has | 10 | 105 vs 90 | Taken: target 60, b becomes 4 |
| 7 | Handicrafts Night | has | 4 | 60 vs 60 | Skipped |
| 6 | Welcome Event | has | 4 | 60 vs 45 | Taken: target 30, b becomes 2. none[5][2] is 15, not 30, so stay in has |
| 5 | Timberwolves Night | has | 2 | 30 vs 30 | Skipped |
| 4 | Study Night | has | 2 | 30 vs 30 | Skipped |
| 3 | Career Panel | has | 2 | 30 vs −∞ | Taken: target 0, b becomes 0. none[2][0] is 0, equal to target, so switch to none |
| 2 | Tubing | none | 0 | 0 vs 0 | Skipped |
| 1 | Carnaval Party | none | 0 | 0 vs 0 | Skipped |

- Because reconstruction is basically undoing what build_tables did, it was easier to implement. 

- Outputs for different budgets:

100:
No valid solution within the budget and with the cultural rule

500:
Events selected: Carnaval Party, Brazilian Professionals Career Panel, Study Night, Brazilian Culture Welcome Event, Halloween Party
Total cost: 1900
Total attendance: 165

1000:
Events selected: Brazilian Professionals Career Panel, Brazilian Culture Welcome Event, Halloween Party
Total cost: 1000

2000:
Events selected: Carnaval Party, Brazilian Professionals Career Panel, Study Night, Brazilian Culture Welcome Event, Halloween Party
Total cost: 1900
Total attendance: 165

4200:
Events selected: Carnaval Party, Tubing, Brazilian Professionals Career Panel, Study Night, Timberwolves Night, Brazilian Culture Welcome Event, Brazilian handicrafts Night, Halloween Party
Total cost: 4200