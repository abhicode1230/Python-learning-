subjects = ["python", "java", "c", "c++", "javascript", "html", "css"]

print("all subjects:", subjects)
print("first subject:", subjects[0])

#adding a new subject
subjects.append("javaScript")
print("after adding JS:", subjects)

#removing a subject
subjects.remove("css")
print("after removing css:", subjects)
print("Total subjects:", len(subjects))
