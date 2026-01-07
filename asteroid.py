import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen):
		pygame.draw.circle(screen, "white", (self.position.x, self.position.y), self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += dt * self.velocity

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			angle = random.uniform(20, 51)
			new_velocity_1 = self.velocity.rotate(angle)
			new_velocity_2 = self.velocity.rotate(-1 * angle)
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			new_1 = Asteroid(self.position.x, self.position.y, new_radius)
			new_2 = Asteroid(self.position.x, self.position.y, new_radius)
			new_1.velocity = new_velocity_1 * 1.2
			new_2.velocity = new_velocity_2 * 1.2
