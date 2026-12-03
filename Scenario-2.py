#Scenario -2: Student performance analyser - *args
# An MCA student may study a different number of subjects depending on the semester.
# The university wants a program that can calculate the student's percentage and grade 
# regardless of the number of subjects

# Problem Statements;
# Develop a funcion using *args that:
# -Accepts marks for any number of subjects
# -CAlculates total and percentage
# -Determines the grade
# -Returns the percetage and grade

def s_p(*args):
    total=sum(args)
    per=total/(len(args)*100)*100
    if per>=90:
        g="A"
    elif per>=80:
        g="B"
    elif per>=70:
        g="C"
    elif per>=60:
        g="D"
    else:
        g="F"
    return per,g
per,g=s_p(85, 90, 78, 88, 92)
print("Percentage:",per)
print("Grade:",g)