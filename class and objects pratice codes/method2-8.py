class HotelRoom:
    base_price_shared_night=5000
    def __init__(self,room_number,night_booked,guest_name):
        self.room_number=room_number
        self.night_booked=night_booked
        self.guest_name=guest_name
    def calculate_total_bill(self):
        if HotelRoom.is_valid_nights(self.night_booked)=="valid number of nights":
            total=self.night_booked*HotelRoom.base_price_shared_night
            return f"Total Bill {total}"
        else:
            return 'Invalid number of nights'
    @classmethod
    def update_base_price(cls,new_price):
        cls.base_price_per_night=new_price
    @staticmethod
    def is_valid_nights(nights):
        if nights>0:
            return "valid number of nights"
        else:
            return "Invalid "
obj=HotelRoom(10,5,"saireddy")
print(obj.calculate_total_bill())

