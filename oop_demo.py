# Object-Oriented Programming   - Python -   ^_^

class Vehicle:
    vehicle_count = 0
    
    def __init__(self, make, model, year, color):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self._mileage = 0
        self.__vin = self._generate_vin()
        
        Vehicle.vehicle_count += 1
    
    def _generate_vin(self):
        import uuid
        return str(uuid.uuid4())[:17].upper()
    
    def drive(self, distance):
        self._mileage += distance
        print(f"{self.make} {self.model} drove {distance} miles.")
        return self._mileage
    
    def display_info(self):
        info = f"{self.year} {self.make} {self.model} - {self.color}"
        info += f"\nMileage: {self._mileage} miles"
        return info
    
    def get_vin(self):
        return f"VIN: {self.__vin[:8]}..."
    
    @classmethod
    def get_vehicle_count(cls):
        return cls.vehicle_count
    
    @staticmethod
    def is_valid_year(year):
        current_year = 2024
        return 1900 <= year <= current_year
    
    def __str__(self):
        return f"{self.year} {self.make} {self.model}"


class Car(Vehicle):
    def __init__(self, make, model, year, color, fuel_type, doors=4):
        super().__init__(make, model, year, color)
        self.fuel_type = fuel_type
        self.doors = doors
        self._fuel_level = 100
    
    def drive(self, distance):
        fuel_needed = distance * 0.05
        
        if fuel_needed > self._fuel_level:
            print(f"Not enough fuel! Need {fuel_needed}% but only have {self._fuel_level}%")
            return self._mileage
        
        self._fuel_level -= fuel_needed
        self._mileage += distance
        
        print(f"{self.make} {self.model} drove {distance} miles.")
        print(f"Remaining fuel: {self._fuel_level:.1f}%")
        return self._mileage
    
    def refuel(self, amount):
        if amount < 0:
            print("Cannot add negative fuel!")
            return
        
        self._fuel_level = min(100, self._fuel_level + amount)
        print(f"Refueled to {self._fuel_level}%")
    
    def display_info(self):
        info = super().display_info()
        info += f"\nFuel Type: {self.fuel_type}, Doors: {self.doors}"
        info += f"\nFuel Level: {self._fuel_level}%"
        return info


class ElectricCar(Car):
    def __init__(self, make, model, year, color, battery_capacity, doors=4):
        super().__init__(make, model, year, color, "Electric", doors)
        self.battery_capacity = battery_capacity
        self._charge_level = 100
    
    def drive(self, distance):
        energy_needed = distance * 0.2
        
        if energy_needed > self._charge_level * self.battery_capacity / 100:
            print(f"Not enough charge! Need {energy_needed}kWh")
            return self._mileage
        
        percent_used = (energy_needed / self.battery_capacity) * 100
        self._charge_level -= percent_used
        self._mileage += distance
        
        print(f"{self.make} {self.model} drove {distance} miles silently.")
        print(f"Remaining charge: {self._charge_level:.1f}%")
        return self._mileage
    
    def charge(self, amount):
        if amount < 0:
            print("Cannot add negative charge!")
            return
        
        self._charge_level = min(100, self._charge_level + amount)
        print(f"Charged to {self._charge_level}%")
        return self._charge_level
    
    def display_info(self):
        info = super().display_info()
        info = info.replace(f"Fuel Level: {self._fuel_level}%", 
                          f"Battery: {self.battery_capacity}kWh, Charge: {self._charge_level}%")
        return info


from abc import ABC, abstractmethod

class Serviceable(ABC):
    @abstractmethod
    def needs_service(self):
        pass
    
    @abstractmethod
    def perform_service(self):
        pass


class ServiceVehicle(Vehicle, Serviceable):
    def __init__(self, make, model, year, color, service_interval=5000):
        super().__init__(make, model, year, color)
        self.service_interval = service_interval
        self.last_service_mileage = 0
    
    def needs_service(self):
        return self._mileage - self.last_service_mileage >= self.service_interval
    
    def perform_service(self):
        if self.needs_service():
            self.last_service_mileage = self._mileage
            print(f"{self} has been serviced.")
            return True
        else:
            print(f"{self} doesn't need service yet.")
            return False


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, color, engine_size):
        super().__init__(make, model, year, color)
        self._engine_size = engine_size
        self._speed = 0
    
    @property
    def engine_size(self):
        return self._engine_size
    
    @engine_size.setter
    def engine_size(self, value):
        if value <= 0:
            raise ValueError("Engine size must be positive")
        self._engine_size = value
    
    @property
    def speed(self):
        return self._speed
    
    def accelerate(self, increment):
        if increment < 0:
            print("Use brake() to slow down!")
            return
        
        self._speed += increment
        print(f"Motorcycle accelerated to {self._speed} mph")
    
    def brake(self, decrement):
        if decrement < 0:
            print("Use accelerate() to speed up!")
            return
        
        self._speed = max(0, self._speed - decrement)
        print(f"Motorcycle slowed to {self._speed} mph")


def main():
    print("=" * 50)
    print("OBJECT-ORIENTED PROGRAMMING DEMONSTRATION")
    print("=" * 50)
    
    print("\n1. CREATING VEHICLES:")
    print("-" * 30)
    
    car1 = Car("Toyota", "Camry", 2022, "Blue", "Gasoline")
    print(f"Created: {car1}")
    
    tesla = ElectricCar("Tesla", "Model 3", 2023, "Red", 75)
    print(f"Created: {tesla}")
    
    bike = Motorcycle("Harley-Davidson", "Sportster", 2021, "Black", 1200)
    print(f"Created: {bike}")
    
    service_car = ServiceVehicle("Ford", "Transit", 2020, "White", 3000)
    print(f"Created: {service_car}")
    
    print("\n\n2. DRIVING VEHICLES (POLYMORPHISM):")
    print("-" * 30)
    
    vehicles = [car1, tesla, bike, service_car]
    
    for vehicle in vehicles:
        print(f"\nDriving {vehicle}:")
        vehicle.drive(100)
    
    print("\n\n3. ENCAPSULATION DEMONSTRATION:")
    print("-" * 30)
    
    print(car1.display_info())
    print(f"\nCar mileage: {car1._mileage}")
    print(f"\n{car1.get_vin()}")
    
    print("\n\n4. PROPERTIES DEMONSTRATION:")
    print("-" * 30)
    
    print(f"Bike engine size: {bike.engine_size}cc")
    bike.engine_size = 1250
    print(f"Bike engine size after modification: {bike.engine_size}cc")
    
    try:
        bike.engine_size = -100
    except ValueError as e:
        print(f"Error: {e}")
    
    print("\n\n5. ABSTRACTION DEMONSTRATION:")
    print("-" * 30)
    
    service_car.drive(3500)
    service_car.perform_service()
    service_car.perform_service()
    
    print("\n\n6. CLASS AND STATIC METHODS:")
    print("-" * 30)
    
    print(f"Total vehicles created: {Vehicle.get_vehicle_count()}")
    print(f"Is 2025 a valid year? {Vehicle.is_valid_year(2025)}")
    
    print("\n" + "=" * 50)
    print("DEMONSTRATION COMPLETE!")
    print("=" * 50)


if __name__ == "__main__":
    main()
