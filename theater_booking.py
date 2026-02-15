total_seats=350
remaining_seats=total_seats

total_bookings=0
total_tickets_sold=0
rejected_booking=0

while remaining_seats >0:
    tickets=(int(input("enter number of tickets(0 to exit):"))) 
    if tickets==0:
        break
     # Validate ticket count (1-15 only)
    if tickets<1 or tickets>15 :
        print("BOOKING REJECTED - Invalid number of tickets")
        rejected_booking +=1
        continue
    # Check seat availability
    if tickets > remaining_seats:
        print("BOOKING REJECTED - Not enough seats available")
        rejected_booking +=1
        continue
      # Check age restriction
    age_valid=True
    for i in range(tickets):
        age= int(input(f"Enter age for person{i+1}:"))
        if age < 12:
            age_valid=False
            break
    if not age_valid:  
            print("BOOKING REJECTED - Age restriction")
            rejected_booking +=1
            continue
      # Confirm booking
    print(f"BOOKING CONFIRMED -{tickets} tickets")
    total_bookings +=1
    total_tickets_sold +=tickets
    remaining_seats -=tickets
    # Stop if theatre is full
    if remaining_seats == 0:
        print("Theatre is now FULL")
        break

print("\nFinal Report:")
print("Total Bookings:",total_bookings)
print("Total Tickets Sold: ",total_tickets_sold)
print("Rejected Bookings:",rejected_booking)
print("Remaining Seats:",remaining_seats)