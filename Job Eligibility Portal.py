print("Welcome to the Job  Portal ;)")
python = input("Are you expert in python ? (yes/no) ")
python = python.lower()
experience = int(input("How many years of experience or projects you have ? "))
bootcamp = input("Do you have a certificate in computer science or for completion of a Bootcamp ? (yes/no) ")
bootcamp = bootcamp.lower()
if (python == "yes") and (experience >=2 or bootcamp == "yes"):
    print("Congratulations !! you have been accepted to advance to the next level of interviews wish you best of luck :)")
else:
    print("Unfortunately your current qualifications doesn't fit in the job requirements wish you best of luck ")