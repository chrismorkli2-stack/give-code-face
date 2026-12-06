# give-code-face
Takes distance in km and whether it is peak time, applies a student
discount, and prints the fare.

# trotro fare estimator
A command-line program that calculates a trotro fare from the distance, peak time and student status.

## How to run main.py

1. Install Python 3 from https://www.python.org/downloads/ if you don't have it. Check with `python --version`.
2. Open the folder containing `main.py` in VS Code (File > Open Folder).
3. Open the terminal in VS Code (Ctrl+`).
4. Run the program:

   ```
   python main.py
   ```

   On Windows, if `python` isn't recognised, use `py main.py` instead.
5. Answer the three prompts: distance in km, peak time (yes/no) and student (yes/no).

Example session:

```
Enter the distance in kilometers: 23
Is it peak time? (yes/no): yes
Are you a student? (yes/no): yes
The fare is: GHS12.96
```

# Live app link
https://pixel-perfect-replay-65413.lovable.app

## Test table

| # | Distance (km) | Peak | Student | Python output | App output |
|---|---------------|------|---------|---------------|------------|
| 1 | 3 | no | no | The fare is: GHS5.00 | The fare is: GHS5.00 |
| 2 | 5 | yes | no | The fare is: GHS6.00 | The fare is: GHS6.00 |
| 3 | 15 | no | yes | The fare is: GHS8.10 | The fare is: GHS8.10 |
| 4 | 23 | yes | yes | The fare is: GHS12.96 | The fare is: GHS12.96 |
| 5 | 0 | no | no | Error: Distance must be more than 0 |  Error: Distance must be more than 0 |

## Reflection

1. What stayed the same: The distance-based fare tiers, peak-hour multiplier (x1.20), student discount (x0.90) and both error messages all carried over unchanged. Python's input() and print() became form fields and a result card, and typed yes/no answers became toggles.
   
2. Differences found: None. I ran five test cases and compared each app result against my Python output in the table above; all matched.

3. What the AI added: A fare breakdown, reset button, dark mode and trotro icon. The breakdown helped users understand their fare; dark mode and the icon were unnecessary but harmless.

4. Next steps: Commuters, students and trotro mates could use it. Before sharing, I would verify fares with real operators, add error handling for blank input, and publish it online.
