#EX:08
student = {   #dictionary
    "name": "Merie",
    "age": 20,
    "skills": ["Python", "C", "Git", "Python"],    #list
    "languages": ("Arabic", "English"),    #tuple
    "favorite_numbers": {7, 13, 7, 20}     #set
}
print(student["name"])
print(student["skills"][0])
student["skills"].append("GitHub")
student["skills"].remove("Python")
student["languages"]=("Arabic","English","french")
student["favorite_numbers"].add(25)
print(len(student["skills"]))
print(max(student["favorite_numbers"]))
student["age"]=21
student["country"]="morocco"
print(student)

#i did it !! the code worked hahahahahahah
#30/08/2026 yayayayayayyayayyy
#the end