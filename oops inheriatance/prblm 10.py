class Phone:
    def call(self):
        print("Making a call")
class Camera:
    def take_photo(self):
          print("Taking a photo")
class SmartPhone(Phone, Camera):
    def browse(self):
        print("Browsing the internet")

sp = SmartPhone()
sp.call()
sp.take_photo()
sp.browse()
