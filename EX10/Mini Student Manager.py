student = { #dictionary
    "name": "Merie",
    "age": 20,
    "skills": ["Python", "C", "Git"],   #list
    "languages": ("Arabic", "English"),  #tuple
    "hobbies": {"walking", "coding", "music"} #set  
}

print(student["name"])
print(student["age"])
print(student["skills"][0])
student["skills"].append("GitHub")
student["languages"]=("Arabic","English","French")
student["hobbies"].add("dancing")
AGE=int(input("what's your age?"))
if AGE<18:
    print("you're a minor")
else:
    print("you're an adult")
student["age"]=AGE
student["country"]="Morocco"
print(len(student["skills"]))
print(len(student["hobbies"]))
print(student)
#31/08/2026
#the end



