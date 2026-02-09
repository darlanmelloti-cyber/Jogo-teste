import time
import random

class Car:
    def __init__(self):
        self.speed = 0  # Speed in km/h
        self.position = 0  # Position in meters
        self.angle = 0  # Angle in degrees (0: straight)

    def accelerate(self):
        acceleration = random.uniform(0.5, 2.5)  # Random acceleration between 0.5 and 2.5 km/h
        self.speed += acceleration
        print(f'Accelerating: {acceleration:.2f} km/h, New Speed: {self.speed:.2f} km/h')

    def turn(self):
        turn_angle = random.uniform(-15, 15)  # Random turn angle between -15 and 15 degrees
        self.angle += turn_angle
        print(f'Turning: {turn_angle:.2f} degrees, New Angle: {self.angle:.2f} degrees')

    def update_position(self):
        distance = self.speed / 3600  # Convert speed to m/s
        self.position += distance
        print(f'Updating Position: {distance:.2f} m, New Position: {self.position:.2f} m')


def simulate_gameplay(duration_in_seconds):
    car = Car()
    start_time = time.time()
    elapsed_time = 0

    while elapsed_time < duration_in_seconds:
        car.accelerate()
        car.turn()
        car.update_position()
        time.sleep(1)  # Wait for 1 second before the next update
        elapsed_time = time.time() - start_time


if __name__ == '__main__':
    simulate_gameplay(60)  # Simulate for 1 minute
