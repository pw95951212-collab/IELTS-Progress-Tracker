import datetime

# This 'Flag' keeps the program running
is_running = True

while is_running:
    print("\n" + "="*30)
    print("--- IELTS BAND SCORE CALCULATOR ---")
    
    # Input Section
    reading = float(input("Enter Reading score: "))
    listening = float(input("Enter Listening score: "))
    writing = float(input("Enter Writing score: "))
    speaking = float(input("Enter Speaking score: "))

    # Math Section
    average = (reading + listening + writing + speaking) / 4
    
    # Goal Logic
    target = 7.0
    if average >= target:
        status = "EXCELLENT (Target Met)"
    elif average >= 6.5:
        status = "GOOD (Standard Entry)"
    else:
        status = f"PRACTICE (Need {target - average:.2f} more)"

    print("-" * 30)
    print(f"Current Average: {average}")
    print(f"Status: {status}")

    # Save to your 1000GB HDD
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open("my_scores.txt", "a") as file:
        file.write(f"[{now}] Score: {average} | {status}\n")
    
    print("Result saved to history!")

    # THE LOOP CONTROL: This asks if you want to go again
    repeat = input("\nDo you want to enter another mock test? (y/n): ")
    if repeat.lower() != 'y':
        is_running = False
        print("\nClosing program... Good luck with your IELTS, Shahid!")