class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class Clark:
    def __init__(self):
        self.head = None 

    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            last = self.head
            while last.next:
                last = last.next
            last.next = new_node
            new_node.prev = last

    def insert_front(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def insert_at_position(self, index, data):
        if index < 0:
            raise IndexError("Index out of bounds.")
        if index == 0 or self.head is None:
            self.insert_front(data)
        else:
            current = self.head
            position = 0
            while current and position < index:
                current = current.next
                position += 1
            if current is None:
                self.insert(data)
            else:
                new_node = Node(data)
                prev_node = current.prev
                new_node.prev = prev_node
                new_node.next = current
                prev_node.next = new_node
                current.prev = new_node

    def search(self, key):
        current = self.head
        position = 0
        while current:
            if current.data == key:
                return position
            current = current.next
            position += 1
        print("Employee not found.")
        return -1

    def get_data(self, position):
        current = self.head
        index = 0
        while current:
            if index == position:
                return current.data
            current = current.next
            index += 1
        return None

    def update(self, position, new_value):
        current = self.head
        index = 0
        while current:
            if index == position:
                current.data = new_value
                return
            current = current.next
            index += 1
    
    def delete(self, key):
        current = self.head
        prev = None
        position = 0

        if current and current.data == key:
            self.head = current.next
            if self.head:
                self.head.prev = None
            return position

        while current and current.data != key:
            prev = current
            current = current.next
            position += 1

        if current is None:
            print("Employee not found.")
            return -1
        
        prev.next = current.next
        if current.next:
            current.next.prev = prev
        return position
    
    def display(self):
        current = self.head
        if current is None:
            print("None")
            return
        while current:
            print(current.data, end=" <-> ")
            current = current.next
        print("None")

def main():
    EmpID = Clark()
    EmpName = Clark()
    HoursWorked = Clark()
    EmpStatus = Clark()
    CivilStatus = Clark()
    Gross = Clark()
    Deduction = Clark()
    Net = Clark()

    while True:
        print("\nMenu:\n1. Insert(before)\n2. Search\n3. Update\n4. Delete\n5. Display\n6. Exit")
        while True:
            choice = input("Choice: ")
            if choice.isdigit() and int(choice) >= 1 and int(choice) <= 6:
                choice = int(choice)
                break
            print("Invalid Input")

        if choice == 1:
            if EmpID.head is None:
                while True:
                    id = input("Enter EmpID: ")
                    if id.isdigit():
                        id = int(id)
                        break
                    print("Invalid Input")

                exists = False
                cur = EmpID.head
                while cur:
                    if cur.data == id:
                        exists = True
                    cur = cur.next

                if exists:
                    print("Employee ID already exists.")
                else:
                    while True:
                        name = input("Enter Employee Name: ")
                        if name.isalpha():
                            break
                        print("Invalid Input")

                    while True:
                        hours = input("Enter Hours Worked: ")
                        if hours.isdigit():
                            hours = float(hours)
                            break
                        print("Invalid Input")

                    while True:
                        status = input("Enter Employee Status (R/P/C/T/O): ").upper()
                        if status.isalpha():
                            break
                        print("Invalid Input")

                    while True:
                        civil = input("Enter Civil Status (S/M/W/D): ").upper()
                        if civil.isalpha():
                            break
                        print("Invalid Input")

                    while True:
                        dependents = input("Enter Number of Dependents: ")
                        if dependents.isdigit():
                            dependents = int(dependents)
                            break
                        print("Invalid Input")

                    while True:
                        performance = input("Enter Employee Performance(Outstanding/VerySatisfactory/Satisfactory/NeedsImprovement): ").lower()
                        if performance.isalpha():
                            break
                        print("Invalid Input")

                    if status == "R":
                        rate_day = 800
                    elif status == "P":
                        rate_day = 600
                    elif status == "C":
                        rate_day = 500
                    elif status == "T":
                        rate_day = 450
                    else:
                        rate_day = 400

                    rate_hour = rate_day / 8

                    if hours > 120:
                        regular = 120
                        overtime = hours - 120
                    else:
                        regular = hours
                        overtime = 0

                    basic = regular * rate_hour
                    overtime_pay = overtime * rate_hour * 1.5

                    if performance == "outstanding" and hours > 120:
                        bonus = basic * 0.08
                    elif performance == "verysatisfactory" and hours == 120:
                        bonus = basic * 0.05
                    elif performance == "satisfactory" and hours >= 100 and hours < 120:
                        bonus = basic * 0.02
                    else:
                        bonus = 0

                    gross = basic + overtime_pay + bonus

                    if gross > 10000:
                        sss = gross * 0.10
                    elif gross > 5000:
                        sss = gross * 0.08
                    else:
                        sss = gross * 0.05

                    if status == "R":
                        wtax = gross * 0.10
                    elif status == "P":
                        wtax = gross * 0.08
                    elif status == "C":
                        wtax = gross * 0.06
                    elif status == "T":
                        wtax = gross * 0.05
                    else:
                        wtax = gross * 0.03

                    if civil == "S":
                        philhealth = 500
                    elif civil == "M":
                        philhealth = 300
                    elif civil == "W":
                        philhealth = 400
                    else:
                        philhealth = 350

                    if civil == "M" and dependents >= 3:
                        philhealth -= 50
                    elif civil == "M" and dependents >= 1:
                        philhealth -= 25

                    if gross <= 1500:
                        pagibig = gross * 0.01
                    else:
                        pagibig = gross * 0.02

                    deduct = sss + wtax + philhealth + pagibig
                    net = gross - deduct

                    EmpID.insert(id)
                    EmpName.insert(name)
                    HoursWorked.insert(hours)
                    EmpStatus.insert(status)
                    CivilStatus.insert(civil)
                    Gross.insert(gross)
                    Deduction.insert(deduct)
                    Net.insert(net)

                    print("Data added Successfully")

            else:
                while True:
                    num = input("Enter before which EmpID: ")
                    if num.isdigit():
                        num = int(num)
                        break
                    print("Invalid Input")

                position = EmpID.search(num)

                if position != -1:
                    while True:
                        id = input("Enter EmpID: ")
                        if id.isdigit():
                            id = int(id)
                            break
                        print("Invalid Input")

                    exists = False
                    cur = EmpID.head
                    while cur:
                        if cur.data == id:
                            exists = True
                        cur = cur.next

                    if exists:
                        print("Employee ID already exists.")
                    else:
                        while True:
                            name = input("Enter Employee Name: ")
                            if name.isalpha():
                                break
                            print("Invalid Input")

                        while True:
                            hours = input("Enter Hours Worked: ")
                            if hours.isdigit():
                                hours = float(hours)
                                break
                            print("Invalid Input")

                        while True:
                            status = input("Enter Employee Status (R/P/C/T/O): ").upper()
                            if status.isalpha():
                                break
                            print("Invalid Input")

                        while True:
                            civil = input("Enter Civil Status (S/M/W/D): ").upper()
                            if civil.isalpha():
                                break
                            print("Invalid Input")

                        while True:
                            dependents = input("Enter Number of Dependents: ")
                            if dependents.isdigit():
                                dependents = int(dependents)
                                break
                            print("Invalid Input")

                        while True:
                            performance = input("Enter Employee Performance(Outstanding/VerySatisfactory/Satisfactory/NeedsImprovement): ").lower()
                            if performance.isalpha():
                                break
                            print("Invalid Input")
                    
                        if status == "R":
                            rate_day = 800
                        elif status == "P":
                            rate_day = 600
                        elif status == "C":
                            rate_day = 500
                        elif status == "T":
                            rate_day = 450
                        else:
                            rate_day = 400
                    
                        rate_hour = rate_day / 8
                    
                        if hours > 120:
                            regular = 120
                            overtime = hours - 120
                        else:
                            regular = hours
                            overtime = 0
                    
                        basic = regular * rate_hour
                        overtime_pay = overtime * rate_hour * 1.5
                    
                        if performance == "outstanding" and hours > 120:
                            bonus = basic * 0.08
                        elif performance == "verysatisfactory" and hours == 120:
                            bonus = basic * 0.05
                        elif performance == "satisfactory" and hours >= 100 and hours < 120:
                            bonus = basic * 0.02
                        else:
                            bonus = 0
                    
                        gross = basic + overtime_pay + bonus
                    
                        if gross > 10000:
                            sss = gross * 0.10
                        elif gross > 5000:
                            sss = gross * 0.08
                        else:
                            sss = gross * 0.05
                    
                        if status == "R":
                            wtax = gross * 0.10
                        elif status == "P":
                            wtax = gross * 0.08
                        elif status == "C":
                            wtax = gross * 0.06
                        elif status == "T":
                            wtax = gross * 0.05
                        else:
                            wtax = gross * 0.03
                    
                        if civil == "S":
                            philhealth = 500
                        elif civil == "M":
                            philhealth = 300
                        elif civil == "W":
                            philhealth = 400
                        else:
                            philhealth = 350
                    
                        if civil == "M" and dependents >= 3:
                            philhealth -= 50
                        elif civil == "M" and dependents >= 1:
                            philhealth -= 25
                    
                        if gross <= 1500:
                            pagibig = gross * 0.01
                        else:
                            pagibig = gross * 0.02
                    
                        deduct = sss + wtax + philhealth + pagibig
                        net = gross - deduct
                    
                        EmpID.insert_at_position(position, id)
                        EmpName.insert_at_position(position, name)
                        HoursWorked.insert_at_position(position, hours)
                        EmpStatus.insert_at_position(position, status)
                        CivilStatus.insert_at_position(position, civil)
                        Gross.insert_at_position(position, gross)
                        Deduction.insert_at_position(position, deduct)
                        Net.insert_at_position(position, net)

                        print("Data added Successfully")

        elif choice == 2:
            if EmpID.head is None:
                print("No employee records available.")
            else:
                while True:
                    num = input("Search Employee ID: ")
                    if num.isdigit():
                        num = int(num)
                        break
                    print("Invalid Input")

                position = EmpID.search(num)

                if position != -1:
                    print("\n--- Search Record ---")
                    print(f"EmpId: {EmpID.get_data(position)}")
                    print(f"EmpName: {EmpName.get_data(position)}")
                    print(f"HoursWorked: {HoursWorked.get_data(position)}")
                    print(f"EmpStatus: {EmpStatus.get_data(position)}")
                    print(f"CivilStatus: {CivilStatus.get_data(position)}")
                    print(f"GrossEarnings: {Gross.get_data(position):.2f}")
                    print(f"Deduction: {Deduction.get_data(position):.2f}")
                    print(f"Net: {Net.get_data(position):.2f}")

        elif choice == 3:
            if EmpID.head is None:
                print("No employee records available.")
            else:
                while True:
                    num = input("Enter Employee ID to update: ")
                    if num.isdigit():
                        num = int(num)
                        break
                    print("Invalid Input")

                position = EmpID.search(num)

                if position != -1:
                    while True:
                        nname = input("Enter Employee Name: ")
                        if nname.isalpha():
                            break
                        print("Invalid Input")

                    while True:
                        nhours = input("Enter Hours Worked: ")
                        if nhours.isdigit():
                            nhours = float(nhours)
                            break
                        print("Invalid Input")

                    while True:
                        nstatus = input("Enter Employee Status (R/P/C/T/O): ").upper()
                        if nstatus.isalpha():
                            break
                        print("Invalid Input")

                    while True:
                        ncivil = input("Enter Civil Status (S/M/W/D): ").upper()
                        if ncivil.isalpha():
                            break
                        print("Invalid Input")

                    while True:
                        ndependents = input("Enter Number of Dependents: ")
                        if ndependents.isdigit():
                            ndependents = int(ndependents)
                            break
                        print("Invalid Input")

                    while True:
                        nperformance = input("Enter Employee Performance(Outstanding/VerySatisfactory/Satisfactory/NeedsImprovement): ").lower()
                        if nperformance.isalpha():
                            break
                        print("Invalid Input")
                                        
                    if nstatus == "R":
                        rate_day = 800
                    elif nstatus == "P":
                        rate_day = 600
                    elif nstatus == "C":
                        rate_day = 500
                    elif nstatus == "T":
                        rate_day = 450
                    else:
                        rate_day = 400
                                        
                    rate_hour = rate_day / 8
                                        
                    if nhours > 120:
                        regular = 120
                        overtime = nhours - 120
                    else:
                        regular = nhours
                        overtime = 0
                                        
                    basic = regular * rate_hour
                    overtime_pay = overtime * rate_hour * 1.5
                                        
                    if nperformance == "outstanding" and nhours > 120:
                        bonus = basic * 0.08
                    elif nperformance == "verysatisfactory" and nhours == 120:
                        bonus = basic * 0.05
                    elif nperformance == "satisfactory" and nhours >= 100 and nhours < 120:
                        bonus = basic * 0.02
                    else:
                        bonus = 0
                                        
                    ngross = basic + overtime_pay + bonus
                                        
                    if ngross > 10000:
                        sss = ngross * 0.10
                    elif ngross > 5000:
                        sss = ngross * 0.08
                    else:
                        sss = ngross * 0.05
                                        
                    if nstatus == "R":
                        wtax = ngross * 0.10
                    elif nstatus == "P":
                        wtax = ngross * 0.08
                    elif nstatus == "C":
                        wtax = ngross * 0.06
                    elif nstatus == "T":
                        wtax = ngross * 0.05
                    else:
                        wtax = ngross * 0.03
                                        
                    if ncivil == "S":
                        philhealth = 500
                    elif ncivil == "M":
                        philhealth = 300
                    elif ncivil == "W":
                        philhealth = 400
                    else:
                        philhealth = 350
                                        
                    if ncivil == "M" and ndependents >= 3:
                        philhealth -= 50
                    elif ncivil == "M" and ndependents >= 1:
                        philhealth -= 25
                                        
                    if ngross <= 1500:
                        pagibig = ngross * 0.01
                    else:
                        pagibig = ngross * 0.02
                                        
                    ndeduct = sss + wtax + philhealth + pagibig
                    nnet = ngross - ndeduct

                    EmpName.update(position, nname)
                    HoursWorked.update(position, nhours)
                    EmpStatus.update(position, nstatus)
                    CivilStatus.update(position, ncivil)
                    Gross.update(position, ngross)
                    Deduction.update(position, ndeduct)
                    Net.update(position, nnet)

                    print("\n--- Displaying Updated Records ---")
                    print(f"\nEmpID: {EmpID.get_data(position)}")
                    print(f"EmpName: {nname}")
                    print(f"HoursWorked: {nhours}")
                    print(f"EmpStatus: {nstatus}")
                    print(f"CivilStatus: {ncivil}")
                    print(f"GrossEarnings: {ngross}")
                    print(f"Deduction: {ndeduct}")
                    print(f"Net: {nnet}")

        elif choice == 4:
            if EmpID.head is None:
                print("No employee records available.")
            else:
                while True:
                    num = input("Enter Employee ID to delete: ")
                    if num.isdigit():
                        num = int(num)
                        break
                    print("Invalid Input")

                position = EmpID.delete(num)

                if position != -1:
                    EmpName.delete(EmpName.get_data(position))
                    HoursWorked.delete(HoursWorked.get_data(position))
                    EmpStatus.delete(EmpStatus.get_data(position))
                    CivilStatus.delete(CivilStatus.get_data(position))
                    Gross.delete(Gross.get_data(position))
                    Deduction.delete(Deduction.get_data(position))
                    Net.delete(Net.get_data(position))

                    print("Employee deleted")

        elif choice == 5:
            if EmpID.head is None:
                print("No employee records available.")
            else:
                print("\n--- Displaying All Records ---")
                EmpID.display()
                EmpName.display()
                HoursWorked.display()
                EmpStatus.display()
                CivilStatus.display()
                Gross.display()
                Deduction.display()
                Net.display()

        elif choice == 6:
            print("Exited Successfully")
            break

main()
############@#@#@#######