print("--- IELTS Progress Analytics ---")

total_score = 0
count = 0

try:
    # We open the file you created yesterday
    with open("my_scores.txt", "r") as file:
        for line in file:
            # This finds the number after "Score: "
            if "Score: " in line:
                # We extract the score and turn it into a number
                score_str = line.split("Score: ")[1].split(" |")[0]
                total_score += float(score_str)
                count += 1
                print(f"Found Test {count}: {score_str}")

    if count > 0:
        overall_avg = total_score / count
        print("----------------------------------")
        print(f"Tests Taken: {count}")
        print(f"Your Lifetime Average: {overall_avg:.2f}")
        
        if overall_avg >= 7.0:
            print("Trend: You are consistently hitting Top-Tier targets!")
        else:
            print(f"Trend: You are {7.0 - overall_avg:.2f} away from a 7.0 average.")
    else:
        print("No scores found yet. Go run ielts.py first!")

except FileNotFoundError:
    print("Error: my_scores.txt not found. Please run your first program once.")