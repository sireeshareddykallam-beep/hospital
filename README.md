# hospital
# Hospital Billing and Patient Classification System

## Project Overview

The Hospital Billing and Patient Classification System is a Python-based application designed to calculate hospital bills and classify patients according to their payment status.

The system processes consultation, diagnostic, and treatment charges, applies conditional concessions, validates billing details, and generates a final bill.

## Objectives

- Calculate total hospital charges.
- Apply concessions based on patient eligibility.
- Validate patient age and billing amounts.
- Calculate the final payable amount.
- Track payments and remaining balances.
- Classify patients based on payment status.

## Technologies Used

- Programming Language: Python
- Concepts: Variables, Data Types, Input/Output, Conditional Statements, Arithmetic Operations, and If-Else Statements.

## Features

1. Patient Information: Collects patient name and age.
2. Charge Calculation: Processes consultation, diagnostic, and treatment charges.
3. Conditional Concessions:
   - Senior citizens (60 years and above) receive a 15% concession.
   - Patients with bills of ₹10,000 or more receive a 10% concession.
   - Only one concession is applied.
4. Billing Validation: Prevents negative charges, invalid ages, and invalid payments.
5. Payment Tracking: Calculates the paid amount and remaining balance.
6. Patient Classification:
   - Fully Paid
   - Partially Paid
   - Unpaid
7. Bill Generation: Displays a complete billing receipt.

## Calculation Process

**Total Bill = Consultation + Diagnostic + Treatment**

**Concession = Total Bill × Concession Percentage**

**Final Bill = Total Bill − Concession**

**Remaining Balance = Final Bill − Amount Paid**

## How to Run the Project

1. Install Python on your computer.
2. Create a project folder named `Hospital Billing System`.
3. Create a Python file named `hospital_billing.py`.
4. Copy the Python program into the file.
5. Open the terminal in the project folder.
6. Run the following command:

```bash
python hospital_billing.py
```

## Expected Output

The application displays patient information, individual hospital charges, total bill, concession amount, final bill, payment details, remaining balance, and patient payment classification.

## Conclusion

This project demonstrates how Python programming concepts can be used to develop a simple hospital billing application. It improves understanding of conditional statements, calculations, input validation, and decision-making.

## Future Enhancements

- Store patient records in a database.
- Generate downloadable PDF bills.
- Add a graphical user interface.
- Support multiple patient records.
- Add different concession policies.

**Note:** This is an educational project and is not intended for actual hospital billing.
