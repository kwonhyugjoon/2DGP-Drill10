from pico2d import *
import game_world
import game_framework
import random

class Bird:

    image = None

    def __init__(self):
        self.x, self.y = random.randint(70, 1530), random.randint(300, 520)
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')

    def draw(self):
        self.image.clip_draw(0, 338, 184, 169, self.x, self.y, 184, 169)


    def update(self):
        pass
