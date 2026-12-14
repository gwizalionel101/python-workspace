import matplotlib.pyplot as plt
subjects = [1, 2, 3, 4, 5]
student_A = [70, 80, 65, 90, 85]
student_B = [60, 75, 80, 70, 95]
plt.plot(subjects, student_A, color="blue",
         marker="o", label="Student A")
plt.plot(subjects, student_B, color="red",
         marker="^", label="Student B")
plt.title("Student Performance Comparison")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.grid()
plt.legend()
plt.show()
  
   

import matplotlib.pyplot as plt
students = [1, 2, 3, 4, 5, 6]
marks = [65, 80, 75, 90, 85, 95]
plt.plot(students, marks, color="blue", marker="^", label="students marks")
plt.title("Students Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid()
plt.legend()
plt.show()
plt.show()