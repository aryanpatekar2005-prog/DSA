class Ticket:
    def __init__(self,Ticket_id):
        self.tid=Ticket_id
        self.next=None

class RailwayReservation:
    def __init__(self):
        self.top=None

    def push(self,Ticket_id):
        new_Ticket=Ticket(Ticket_id)
        new_Ticket.next=self.top
        self.top=new_Ticket
        print("Ticket added!")

    def display(self):
        temp=self.top
        while temp:
            print(f"Booked Ticket ID:{temp.tid}")
            temp=temp.next

    def cancel(self):
        temp=self.top
        print("\nCancelled Ticket ID:",temp.tid)
        self.top=self.top.next
        temp=None

    def search(self,Ticket_id):
        temp=self.top
        while temp:
            if temp.tid==Ticket_id:
                print("\nThe ticket is present,Ticket ID:",temp.tid)
                return
            temp=temp.next
        print("\nTicket is NOT present!")

    def display_total_no(self):
        temp=self.top
        count=0
        while temp:
            count+=1
            temp=temp.next
        print("\nTotal number of booked tickets:",count)

t1=RailwayReservation()
while True:
    print("Enter your choice:\n1.Add ticket 2.Display all tickets 3.Cancel ticket 4.Search Ticket 5.Total number of booked tickets 6.Exit")
    ch=input("Choice:")
    match ch:
        case "1":
            Ticket_id=int(input("Enter ticket ID:"))
            t1.push(Ticket_id)
        case "2":
            t1.display()
        case "3":
            t1.cancel()
        case "4":
            a=int(input("Enter ticket ID to search:"))
            t1.search(a)
        case "5":
            t1.display_total_no()
        case "6":
            print("Exiting...")
            break
        case _:
            print("Invalid option")


        
