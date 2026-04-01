import matplotlib.pyplot as plt

student = ["Ali", "Ahmad", "Sara", "Usman", "Ayesha"]
maths = [85, 78, 92, 70, 80]
physics = [80, 82, 85, 75, 90]
chemistry = [78, 79, 88, 72, 84]

fig, axs = plt.subplots(2,3, figsize=(15, 10))

# Bar Chart – Average Marks per Student
avr_marks = [(m+p+c)/3 for m,p,c in zip(maths,physics,chemistry)]
axs[0,0].bar(student, avr_marks, color='blue', label='Average Marks')
axs[0,0].set_title("Average Marks per Student", fontsize=16, fontweight='bold')
axs[0,0].set_xlabel("Students")
axs[0,0].set_ylabel("Average Marks")
axs[0,0].legend()

# Line Chart –  Subject comparison
axs[0,1].plot(student, maths, marker='o', label='Maths')
axs[0,1].plot(student, physics, marker='s', label='Physics')
axs[0,1].plot(student, chemistry, marker='^', label='Chemistry')
axs[0,1].set_title("Subject Comparison", fontsize=16, fontweight='bold')
axs[0,1].set_xlabel("Students")
axs[0,1].set_ylabel("Marks")
axs[0,1].legend()
axs[0,1].grid(True)

# pie chart - Total marks share
total_marks = [sum(maths), sum(physics), sum(chemistry)]
labels = ['Maths', 'Physics', 'Chemistry']
axs[0,2].pie(total_marks, labels=labels, autopct='%1.1f%%', startangle=90)
axs[0,2].set_title("Total Marks Share", fontsize=16, fontweight='bold')
axs[0,2].axis('equal')
axs[0,2].legend(labels)

#scatter plot - Maths vs Physics
axs[1,0].scatter(maths, physics)
axs[1,0].set_title("Maths vs Physics", fontsize=16, fontweight='bold')
axs[1,0].set_xlabel("Maths Marks")
axs[1,0].set_ylabel("Physics Marks")
axs[1,0].grid(True)

# histogram - Marks distribution
all_marks = maths + physics + chemistry
axs[1,1].hist(all_marks, bins=5, edgecolor='black')
axs[1,1].set_title("Marks Distribution", fontsize=16, fontweight='bold')
axs[1,1].set_xlabel("Marks")
axs[1,1].set_ylabel("Frequency")
axs[1,1].grid(True)
# horizontal bar chart - Topper Ranking
avg_marks = {s:(m+p+c)/3 for s,m,p,c in zip(student, maths, physics, chemistry)}
sorted_avg = dict(sorted(avg_marks.items(), key=lambda item: item[1], reverse=True))
axs[1,2].barh(list(sorted_avg.keys()), list(sorted_avg.values()), color='green')
axs[1,2].set_title("Topper Ranking", fontsize=16, fontweight='bold')
axs[1,2].set_xlabel("Average Marks")    
axs[1,2].set_ylabel("Students")
axs[1,2].grid(True)

fig.suptitle("Student Performance Analytics Dashboard", fontsize=18, fontweight='bold')

plt.tight_layout()
plt.show()