tamil = 85
english = 90
maths = 95
science = 88
social = 80
total = tamil + english + maths + science + social
print("Total Mark:", total)
print("Highest Mark:", max(tamil, english, maths, science, social))
print("Lowest Mark:", min(tamil, english, maths, science, social))
cutoff = (maths + science + social) / 3
print("Cutoff:", cutoff)