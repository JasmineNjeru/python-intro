
subject = {"Mathematics", "English", "Science","History", "Mathematics"}
day = ("Monday", " Wednesday", "Thursday", "Friday", "Monday")
print(list(zip(subject,day)))

timetable = (subject, day)
print("timetable:", subject,day)
timetable.sort()
