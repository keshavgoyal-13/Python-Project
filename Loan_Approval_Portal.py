is_employed = input("Enter Emplyment Status (True/False): ")
annual_income = int(input("Enter Annual Income: "))
credit_score = int(input("Enter Credit Score: "))
has_cosigner = input("Enter if the Applicant has Cosigner (True/False): ")

if (is_employed=="True"):
    if annual_income >= 45000:
        if credit_score >= 700:
            print("Loan Approved! You meet all the standard criteria.")
        else:
            if credit_score >= 600:
                if (has_cosigner=="True"):
                    print("Loan Approved with a Co-signer.")
                else:
                    print("Loan Denied: A credit score below 700 requires a co-signer.")
            else:
                print("Loan Denied: Credit score is too low.")
    else:
        print("Loan Denied: Income does not meet the minimum requirement of $45,000.")
else:
    print("Loan Denied: You must be employed to qualify for this loan.")