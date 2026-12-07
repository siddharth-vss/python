# Assignment 4 - Q11
# Class Time with operator overloading using __add__ to add two Time objects.

class Time:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __add__(self, other):
        total_minutes = self.minutes + other.minutes
        extra_hours = total_minutes // 60
        final_minutes = total_minutes % 60
        final_hours = self.hours + other.hours + extra_hours
        return Time(final_hours, final_minutes)

    def display(self):
        print("{}h {}m".format(self.hours, self.minutes))

t1 = Time(2, 45)
t2 = Time(1, 30)
t3 = t1 + t2

print("Time 1:", end=" ")
t1.display()
print("Time 2:", end=" ")
t2.display()
print("Time 1 + Time 2:", end=" ")
t3.display()

# -------Output-------
# Time 1: 2h 45m
# Time 2: 1h 30m
# Time 1 + Time 2: 4h 15m
