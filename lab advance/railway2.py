import uuid

#couple of stuff sill be altered when we add the db
class Station:
    def __init__(self, name: str, location: tuple, stationary: bool = True):
        self.name = name
        self.location = location
        self.trains = []
    def get_train(self, name: str = None):
        if name:
            return self.trains
            
        return None

    def add_train(self,train):
        self.trains.append(train)
    

class Train:
    def __init__(self, name: str, car_number: int, seats: int, class_type: tuple, stationary: bool = True):
        self.name = name
        self.stationary = stationary
        self.seats = seats
        self.car_number = car_number
        self.bookedSeats = []
        self._trainStops = []
        self.class_type = class_type
        # Add cars for each class type
        self.cars = [car(cls, seats // len(class_type), 100.0 + i * 50) for i, cls in enumerate(class_type)]

    def get_train_info(self, name: str = None):
        if name:
            return f"train {self.name} with class type(s): {self.class_type} has {len(self.bookedSeats)}/{self.seats} booked seats. its stops are: {[s.name for s in self._trainStops]}"
        return "no information available"

    def add_stop(self, station: 'Station'):
        self._trainStops.append(station)
        station.add_train(self)

    def book_seats(self, user, class_type):
        # Find car with matching class_type
        for c in self.cars:
            if c.class_level == class_type:
                ticket_obj = c.book_seat(user, self)
                if ticket_obj:
                    self.bookedSeats.append(ticket_obj.seat_number)
                    return ticket_obj
        return None


class car:
    def __init__(self, class_level, total_seats, price):
        self.class_level = class_level
        self.total_seats = total_seats
        self.price = price
        self.booked = {}

    def book_seat(self, user, train):
        if len(self.booked) < self.total_seats:
            seat_number = len(self.booked) + 1
            ticket_obj = ticket(user, train, self, seat_number, self.price)
            self.booked[seat_number] = ticket_obj
            return ticket_obj
        return None

class user:
    def __init__(self,name):
        self.name=name
        self.__password=""
        self.__email=""
        self.ticket=[]
    def login(self,name,password):
        if name == self.name and password == self.__password:
            return True
        return False
    def signup(self,name,email,password):
        self.name=name
        self.__email=email
        self.__password=password
        print("account created succesfully")
    def book_ticket(self, train:Train, class_type: str):
        ticket = train.book_seats(self, class_type)
        if ticket:
            self.ticket.append(ticket)
            return ticket
        return None

# Fix ticket QR code generation to avoid saving file if not needed
class ticket:
    def __init__(self, user: 'user', train: Train, car: car, seat_number: int, price: float):
        self.user = user
        self.train = train
        self.car = car
        self.seat_number = seat_number
        self.price = price
        self.qr_code = self.generate_qr()

    def generate_qr(self):
        qr_data = f"{self.train.name}-{self.seat_number}-{self.user.name}"
        # Only generate QR code if qrcode is installed
        try:
            import qrcode
            qr = qrcode.make(qr_data)
            # Optionally save or just return the QR object
            # qr.save(f"{self.train.name}_{self.seat_number}.png")
            return qr
        except ImportError:
            return qr_data

class inspector:
    def scan_qr(ticket, train):
        if ticket.train == train:
            return "Valid Ticket "
        return "Invalid Ticket "
    
    
class trip:
    def __init__(self, train: Train, origin: Station, destination: Station, departure_time: str, arrival_time: str):
        self.train = train
        self.origin = origin
        self.destination = destination
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.trip_id = str(uuid.uuid4())
    def get_trip_info(self):
        return f"Trip ID: {self.trip_id}, Train: {self.train.name}, From: {self.origin.name}, To: {self.destination.name}, Departure: {self.departure_time}, Arrival: {self.arrival_time}"
    def update_schedule(self, departure_time: str, arrival_time: str):
        self.departure_time = departure_time
        self.arrival_time = arrival_time
    def cancel_trip(self):
        self.train = None
        self.origin = None
        self.destination = None
        self.departure_time = None
        self.arrival_time = None
    def reschedule_trip(self, new_departure_time: str, new_arrival_time: str):
        self.departure_time = new_departure_time
        self.arrival_time = new_arrival_time
    def change_train(self, new_train: Train):
        self.train = new_train
    def change_stations(self, new_origin: Station, new_destination: Station):
        self.origin = new_origin
        self.destination = new_destination
                
                
                
if __name__ == "__main__":
    # Create stations
    station_a = Station("Station A", (0, 0))
    station_b = Station("Station B", (10, 10))
    station_c = Station("Station C", (20, 20))
    # Create a train
    train_1 = Train("Express 1", 5, 100, ("Economy", "Business"))
    train_1.add_stop(station_a)
    train_1.add_stop(station_b)
    train_1.add_stop(station_c)
    print(train_1.get_train_info("Express 1"))
    # Create a user and sign up
    user_1 = user("john_doe")
    user_1.signup("john_doe", "ahmed123@gmail.com", "password123")
    # Book a ticket
    ticket_1 = user_1.book_ticket(train_1, "Economy")
    if ticket_1:
        print(f"Ticket booked for {user_1.name} on train {train_1.name}")
    else:
        print("Failed to book ticket")
    # Create a trip
    trip_1 = trip(train_1, station_a, station_c, "10:00 AM", "12:00 PM")
    print(trip_1.get_trip_info())
    # Scan ticket QR code
    result = inspector.scan_qr(ticket_1, train_1)
    print(result)
    # Update trip schedule
    trip_1.update_schedule("11:00 AM", "1:00 PM")
    print(trip_1.get_trip_info())
    # Cancel the trip
    trip_1.cancel_trip()
    print(trip_1.get_trip_info())
    # Reschedule the trip
    trip_1.reschedule_trip("2:00 PM", "4:00 PM")
    print(trip_1.get_trip_info())
    # Change the train
    train_2 = Train("Express 2", 5, 100, ("Economy", "Business"))
    trip_1.change_train(train_2)
    print(trip_1.get_trip_info())
    # Change the stations
    trip_1.change_stations(station_b, station_c)
    print(trip_1.get_trip_info())
    # Scan ticket QR code with the new train
    result = inspector.scan_qr(ticket_1, train_2)
    print(result)
    result = inspector.scan_qr(ticket_1, train_1)
    print(result)
    # Attempt to log in
    login_success = user_1.login("john_doe", "password123")
    print(f"Login successful: {login_success}")
    login_failure = user_1.login("john_doe", "wrongpassword")
    print(f"Login successful: {login_failure}")