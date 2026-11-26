
# Hospital Billing and Patient Classification System

print("======================================")
print(" HOSPITAL BILLING MANAGEMENT SYSTEM")
print("======================================")

# Patient Details
patient_name = input("Enter Patient Name: ")
patient_age = int(input("Enter Patient Age: "))

print("\nEnter Hospital Charges")

consultation = float(input("Consultation Charges: "))
diagnostic = float(input("Diagnostic Charges: "))
treatment = float(input("Treatment Charges: "))

# Validate Charges
if consultation < 0 or diagnostic < 0 or treatment < 0:
    print("\nError: Charges cannot be negative.")

elif patient_age <= 0 or patient_age > 120:
    print("\nError: Invalid patient age.")

else:
    # Calculate Total Bill
    total_bill = consultation + diagnostic + treatment

    print("\nTotal Bill Before Concession:", total_bill)

    # Apply Conditional Concession
    concession = 0

    if patient_age >= 60:
        concession = total_bill * 0.15
        print("Senior Citizen Concession: 15%")

    elif total_bill >= 10000:
        concession = total_bill * 0.10
        print("High Bill Concession: 10%")

    else:
        print("No Concession Applied")

    # Final Bill
    final_bill = total_bill - concession

    # Payment Details
    print("\nEnter Payment Details")
    payment = float(input("Enter Amount Paid: "))

    if payment < 0:
        print("Error: Payment cannot be negative.")

    elif payment > final_bill:
        print("Error: Payment cannot exceed final bill.")

    else:
        balance = final_bill - payment

        # Patient Classification
        if balance == 0:
            status = "Fully Paid"
        elif payment > 0:
            status = "Partially Paid"
        else:
            status = "Unpaid"

        # Final Bill Receipt
        print("\n======================================")
        print("          HOSPITAL BILL")
        print("======================================")

        print("Patient Name:", patient_name)
        print("Patient Age:", patient_age)
        print("Consultation Charges:", consultation)
        print("Diagnostic Charges:", diagnostic)
        print("Treatment Charges:", treatment)
        print("--------------------------------------")
        print("Total Bill:", total_bill)
        print("Concession:", concession)
        print("Final Bill:", final_bill)
        print("Amount Paid:", payment)
        print("Remaining Balance:", balance)
        print("Payment Classification:", status)

        print("======================================")
        print("       THANK YOU!")
        print("======================================")
