from data import marks,subjects
from analysis import (analyze_student , subject_marks , top_n_students , pass_failed_count)

def main ():
  avg, total, grades, topper = analyze_student(marks)
  while True :

    print("\n=== STUDENTS MARKS ANALYZER ===")
    print("1.) Show all results")
    print("2.) Show Topper")
    print("3.) Show top 5 students")
    print("4.) Subject wise analysis")
    print("5.) pass/fail count")
    print("6.) Show raw marks")
    print("7.) Exit")
    
    choice = (input("ENTER CHOICE : "))

    if choice == "1":
     for i in range(len(avg)):
       print("\nSTUDENT",i+1,
             "\nAVG:",round(avg[i],2),
             "\nTOTAL:",total[i],
             "\nGRADE:",grades[i]) 
     
    elif choice == "2":
       print("Topper: Student", topper + 1) 

    elif choice == "3":
      top = top_n_students(total)
      for i in top:
        print("STUDENT",i+1,"TOTAL",total[i])

    elif choice == "4":
        avg_sub, max_sub = subject_marks(marks)
        for i in range(len(subjects)):
                print(subjects[i], "Avg:", round(avg_sub[i], 2), "Max:", max_sub[i])
                
    elif choice == "5":
            p, f = pass_failed_count(avg)
            print("Passed:", p, "Failed:", f)

    elif choice == "6":
            print(marks)
            
    elif choice == "7":
        print("Exiting ....")  

        break      

    else:
            print("Invalid choice")

if __name__ == "__main__":
    main()

         
      

        
