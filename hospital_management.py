import db_connect

def add_patient():
    con = db_connect.connect()
    cursor = con.cursor()
    name = input("Enter patient name: ")
    age = input("Enter age: ")
    disease = input("Enter disease: ")
    query = "INSERT INTO patients (name, age, disease) VALUES (%s, %s, %s)"
    values = (name, age, disease)
    cursor.execute(query, values)
    con.commit()
    print("Patient added successfully!")
    cursor.close()
    con.close()

def main():
    while True:
        print("\n--- Hospital Management System ---")
        print("1. Add Patient")
        print("2. Exit")
        choice = input("Enter choice: ")
        if choice == '1':
            add_patient()
        elif choice == '2':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
