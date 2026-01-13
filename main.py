import sys
import pygame, constants
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"""Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}""")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0
    
    # create container groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    # assign classes to containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # create player object
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    #create asteroid field
    asteroidField = AsteroidField()

    while True:
      log_state()
      
      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          return

      #updates everything in updatable container  
      updatable.update(dt)
      
      # player collision check
      for asteroid in asteroids:
        if asteroid.collides_with(player):
          log_event("player_hit")
          print("Game over!")
          sys.exit()
      
      # shot collision check
      for asteroid in asteroids:
        for shot in shots:
          if asteroid.collides_with(shot):
            log_event("asteroid_shot")
            asteroid.split()
            shot.kill()

      screen.fill("black")
      
      # draws everything in drawable container
      for d in drawable:
        d.draw(screen)
      
      pygame.display.flip()

      # limit framerate to 60 FPS
      dt = game_clock.tick(60) / 1000


if __name__ == "__main__":
    main()
