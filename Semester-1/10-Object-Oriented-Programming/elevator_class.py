# define your Elevator class (blueprint) here
class Elevator:
    def __init__(self, num_floors):
        self.total_floors = num_floors
        self.current_floor = 1
    
    def report(self):
        print(f"The elevator is on floor {self.current_floor}")
    
    def go_to(self, desired_floor):
        if desired_floor < 1 or desired_floor > self.total_floors:
            print(f"There is no floor {desired_floor}")
        elif desired_floor == self.current_floor:
            print(f"Already on floor {desired_floor}")
        elif desired_floor > self.current_floor:
            print(f"Going up to floor {desired_floor}")
            self.current_floor = desired_floor
        else:
            print(f"Going down to floor {desired_floor}")
            self.current_floor = desired_floor

if __name__ == "__main__":
    # try out your class here: this is the example from the description
    bobst = Elevator(12)    # an elevator in a 12-floor building
    bobst.report()          # prints The elevator is on floor 1
    bobst.go_to(5)          # prints Going up to floor 5
    bobst.go_to(2)          # prints Going down to floor 2
    bobst.go_to(15)         # prints There is no floor 15
    bobst.report()          # prints The elevator is on floor 2
