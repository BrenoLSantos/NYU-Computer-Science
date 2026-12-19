# define your Rectangle class here
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def get_area(self):
        """provides the area of the rectangle when called
        Returns: 
            int: the height of the rectangle multiplied by its width
        """
        return self.width * self.height
    def get_perimeter(self):
        """provides the perimeter of the rectangle when called
        Returns: 
            int: the sum of all the sides of the rectangle
        """
        return 2 * self.width + 2 * self.height
    def draw_rectangle(self):
        """creates a pattern made of * and line breaks with the height and width provided
        Returns: 
            new string (str): the combination of stars and line breaks based on the provided values
        """
        new_string = ''
        for line in range(self.height):
            new_string += f'{self.width * "*"}\n'
        return new_string

# unit tests
def run_tests():
    # --- Test Case 1: Rectangle(5, 10) ---
    r1 = Rectangle(5, 10)

    assert r1.get_area() == 50, 'r1.get_area() did not return 50'
    assert r1.get_perimeter() == 30, 'r1.get_perimeter() did not return 30'

    # Expected drawing: 5 stars plus a newline, repeated 10 times
    expected_drawing_1 = "*****\n*****\n*****\n*****\n*****\n*****\n*****\n*****\n*****\n*****\n"
    assert r1.draw_rectangle() == expected_drawing_1, 'r1.draw_rectangle() returned incorrect string for 5x10'

    # --- Test Case 2: Rectangle(3, 5) (from the description) ---
    r2 = Rectangle(3, 5)

    assert r2.get_area() == 15, 'r2.get_area() did not return 15'
    assert r2.get_perimeter() == 16, 'r2.get_perimeter() did not return 16'

    # Expected drawing written out as shown in the description
    expected_drawing_2 = "***\n***\n***\n***\n***\n"
    assert r2.draw_rectangle() == expected_drawing_2, 'r2.draw_rectangle() returned incorrect string for 3x5'

    print("All unit tests passed successfully!")


if __name__ == "__main__":
    # run the unit tests when you click Run
    run_tests()
