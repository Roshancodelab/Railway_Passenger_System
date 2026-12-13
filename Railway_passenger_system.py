stations = {
    "HYB": "Hyderabad",
    "WGL": "Warangal",
    "SC": "Secunderabad",
    "VSKP": "Visakhapatnam",
    "BZA": "Vijayawada"
}

def process_name(name):
    name = name.strip()

    if name == "":
        print("Invalid Passenger Name")
        return None

    name = name.title()

    words = name.split()

    first_name = words[0]
    last_name = words[-1]

    char_count = len(name.replace(" ", ""))

    print("\nPassenger Information")
    print("Passenger Name:", name)
    print("First Name:", first_name)
    print("Last Name:", last_name)
    print("Character Count (excluding spaces):", char_count)

    return name

def validate_pnr(pnr):
    pnr = pnr.strip()

    if len(pnr) != 10:
        print("Invalid PNR: Must contain exactly 10 digits")
        return False

    if not pnr.isdigit():
        print("Invalid PNR: Must contain digits only")
        return False

    print("Valid PNR Number")
    return True

def validate_train(train):
    train = train.strip()

    if train == "" or not train.isdigit():
        print("Invalid Train Number")
        return False

    print("Valid Train Number")
    return True

def process_station(station):
    station = station.strip().upper()

    if station in stations:
        station = stations[station]

    return station.title()

def validate_stations(boarding, destination):
    boarding = process_station(boarding)
    destination = process_station(destination)

    if boarding.lower() == destination.lower():
        print("Invalid Booking: Boarding and Destination stations are same")
        return None, None

    return boarding, destination

def generate_ticket(name, pnr, train, boarding, destination):

    print("\n===================================")
    print("       RAILWAY CONFIRMED TICKET")
    print("===================================")
    print("Passenger Name :", name)
    print("PNR Number     :", pnr)
    print("Train Number   :", train)
    print("Boarding       :", boarding)
    print("Destination    :", destination)
    print("===================================")
    print("       BOOKING CONFIRMED")
    print("===================================")

print("RAILWAY PASSENGER INFORMATION SYSTEM")

name = input("\nEnter Passenger Full Name: ")
pnr = input("Enter PNR Number: ")
train = input("Enter Train Number: ")
boarding = input("Enter Boarding Station: ")
destination = input("Enter Destination Station: ")

name = process_name(name)

pnr_valid = validate_pnr(pnr)
train_valid = validate_train(train)

boarding, destination = validate_stations(
    boarding, destination
)

if (name is not None and
    pnr_valid and
    train_valid and
    boarding is not None and
    destination is not None):

    generate_ticket(
        name, pnr.strip(), train.strip(),
        boarding, destination
    )

else:
    print("\nBOOKING FAILED")
    print("No Confirmed Ticket Generated.")