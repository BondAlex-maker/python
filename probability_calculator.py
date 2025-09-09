from collections import Counter
import copy
import random


class Hat:
    def __init__(self, **kwargs):
        self.contents = []
        if len(kwargs.items()) == 0:
            raise ValueError("Please provide more arguments")
        for k, v in kwargs.items():
            for i in range(v):
                self.contents.append(k)

    def __str__(self):
        return str(self.contents)

    def draw(self, num_of_balls_drawn):
        balls = []

        for ball in range(num_of_balls_drawn):
            if len(self.contents) == 0:
                return balls
            idx = random.randint(0, len(self.contents) - 1)
            balls.append(str(self.contents[idx]))
            self.contents.pop(idx)
        return balls


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    count = 0
    for i in range(num_experiments):
        expected_balls_list = []
        hat_copy = copy.deepcopy(hat)
        balls_list = hat_copy.draw(num_balls_drawn)
        for color, times in expected_balls.items():
            for i in range(times):
                expected_balls_list.append(color)

        if not Counter(expected_balls_list) - Counter(balls_list):
            count += 1
    return f'{count / num_experiments:.3f}'


hat1 = Hat(black=6, red=4, green=3)
probability = experiment(hat=hat1,
                         expected_balls={'red': 2, 'green': 1},
                         num_balls_drawn=3,
                         num_experiments=2000)
print(probability)
