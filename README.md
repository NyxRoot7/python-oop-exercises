# Python OOP Exercises

Python implementation of core Object-Oriented Programming principles through a vehicle management system.

## Quick Start
```bash
python oop_demo.py
```

## Core Implementation

### Vehicle Hierarchy
```python
Vehicle → Car → ElectricCar  # Multi-level inheritance
Motorcycle                   # Property decorators
ServiceVehicle              # Multiple inheritance with Serviceable ABC
```

### Key Concepts
- **Inheritance**: `super()` usage and method overriding
- **Encapsulation**: `_protected` and `__private` attributes
- **Polymorphism**: Different `drive()` implementations per vehicle type
- **Abstraction**: `Serviceable` ABC with required methods
- **Properties**: Validated getters/setters via decorators

## Usage
```python
from oop_demo import Car, ElectricCar
car = Car("Toyota", "Camry", 2023, "Blue", "Gasoline")
car.drive(100)  # Polymorphic behavior
```

## Design Patterns
- Template Method (method overriding)
- Strategy (polymorphic behaviors)
- Interface segregation (ABC)
- Composition over inheritance

## Requirements
Python 3.8+, no external dependencies.

## License
MIT
