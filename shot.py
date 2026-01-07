import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH

class Shot(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen):
		pygame.draw.circle(screen, "white", (self.position.x, self.position.y), SHOT_RADIUS, LINE_WIDTH)

	def update(self, dt):
		self.position += dt * self.velocity
