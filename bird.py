from pico2d import *
import game_world
import game_framework
import random

TIME_PER_ACTION = 0.2
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14

PIXEL_PER_METER = 10 / 0.3
WING_SPEED_KMPH = 2.0
WING_SPEED_MPM = (WING_SPEED_KMPH * 1000.0 / 60.0)
WING_SPEED_MPS = (WING_SPEED_MPM / 60.0)
WING_SPEED_PPS = (WING_SPEED_MPS * PIXEL_PER_METER)

bird_sprite = [[0,335],[181,335],[363,335],[545,335],[727,335],[0,166],[181,166],[363,166],[545,166],[727,166],[0,0],[181,0],[363,0],[545,0]]

class Bird:

    image = None

    def __init__(self):
        self.x, self.y = random.randint(70, 1530), random.randint(300, 560)
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.frame = 0
        self.dir = random.choice([-1, 1])

    def draw(self):
        if self.dir == 1:
            self.image.clip_draw(bird_sprite[int(self.frame)][0], bird_sprite[int(self.frame)][1], 184, 167, self.x, self.y, 55, 50)
        elif self.dir == -1:
            self.image.clip_composite_draw(bird_sprite[int(self.frame)][0], bird_sprite[int(self.frame)][1], 184, 167, 0, 'h', self.x, self.y, 55, 50)

    def update(self):
        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 14
        self.x += self.dir * WING_SPEED_PPS * game_framework.frame_time * PIXEL_PER_METER
        if self.x < 70 or self.x > 1530:
            self.dir *= -1
