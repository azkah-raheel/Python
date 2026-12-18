# Python Lab: Travel & transport analysis with pandas

What this code does (transport_analysis.py):-

1. Counts & groups data (.value_counts() and .groupby()): Found the most used mode of transport (Bike, Car, Bus/Metro, Rickshaw, Walking) and checked the average travel time and daily cost for each.
2. Creates a new column (.apply() with axis=1): Wrote a simple function to label each trip as Quick &amp; Cheap, Regular, or Long based on both travel minutes and daily cost.
3. Chains functions together (.query() and .groupby()): Filtered only the Long commutes to see which transport mode people use most for longer trips.
4. Make a simple bar chart (matplotlib): Plotted the most used transport modes so it is easier to read than just terminal text.

Mistakes I made while doing this:-
• Forgot to put axis=1 when using .apply() across multiple rows and got a HUGE error, at first.
• Took me a few tries to put all the brackets in the right place when chaining functions together. Parentheses are so easy to miss, and it messes up the whole code.
