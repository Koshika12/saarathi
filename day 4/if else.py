marks = int(input("Enter marks:"))
if marks >= 98:
  grade = "A+"
elif marks >= 80:
  grade ="A"
elif marks >= 70:
  grade = "B+"
elif marks >= 60:
  grade = "B"
else:
  grade = "C or below"
print(f"Marks {marks}: grade {grade}")
