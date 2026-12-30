# \# Reflection

# 

# \## Challenges

# \- Setting up was new to me: PowerShell blocked the virtual environment script, and I had to work out which terminal and folder to use.

# \- The first A\* repair got stuck when room R1 was closed. The fix, suggested by Claude, was to move the most restricted class first and drop dead ends early.

# 

# \## Lessons learned

# \- A timetable can have no clashes and still be poor. Plain CSP had a penalty of 18, worse than greedy at 16, until hill climbing reduced it to 0.

# \- Repairing is better than rebuilding. When room R2 closed, A\* moved 1 class and greedy rebuilding moved 12.

# 

# \## Limitations

# \- The data is small and made up, so I do not know how it performs for a real university.

# \- A\* reduces the number of moved classes, not the penalty.

# \- The calendar export covers one fixed week.

# 

# \## Future work

# \- Test with larger data, add more teacher preferences and repeat calendar events every week.

