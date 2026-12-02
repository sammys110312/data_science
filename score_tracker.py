import matplotlib.pyplot as plt

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
scores = [75, 85, 90, 70, 60, 80, 95]
plt.plot(days, scores, color =  "blue", marker = "o", linestyle = "--", linewidth = 2)
plt.title("Weekly Scores")
plt.xlabel("Days of the Week")
plt.ylabel("Scores")
plt.grid(True)
plt.show()

plt.bar(days, scores, color = "orange")
plt.title("Attendance this week (%)")
plt.xlabel("Days")
plt.ylabel("Percentage attendance of class")
plt.grid(axis = "y")
plt.show()
