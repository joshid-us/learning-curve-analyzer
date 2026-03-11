# Learning Curve Analyzer

This Python program models a learning curve for a repeated task using the formula:

y = kx^n

where:
- `y` = cycle time
- `k` = first cycle time
- `x` = cycle number
- `n` = slope

The program asks the user for the first cycle time, the desired cycle time, and the slope. It then calculates and prints the cycle time for each cycle until the goal time is achieved. The program also calculates and reports the learning percent.

## Concepts demonstrated
- Python programming
- Functions
- Loops
- Input validation
- Conditional logic
- Mathematical modeling
- Engineering computation

## Inputs
- First cycle time
- Desired cycle time
- Slope (`n`)

## Outputs
- Cycle number for each iteration
- Cycle time for each iteration
- Message indicating when the goal is achieved
- Number of cycles required to reach the goal
- Learning percent

## Error checking
The program validates that:
- all inputs are numeric
- first cycle time is greater than 0
- desired cycle time is greater than 0
- slope is less than 0
- first cycle time is greater than desired cycle time

The program also checks whether 100 cycles have been reached and asks the user whether to continue or end the program.

## Course
ENGR 103 – Engineering Computation and Algorithmic Thinking  
Oregon State University
