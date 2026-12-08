import random
import pygame

pygame.init()

width, height = 800, 600
Mouse_radius = 10
radius = 20


screen = pygame.display.set_mode((800,600))
font = pygame.font.SysFont(None, 48)
title_font = pygame.font.SysFont(None, 96)
x_font = pygame.font.SysFont(None, 120)
clock = pygame.time.Clock()
pygame.display.set_caption("X-game")


title_text = title_font.render("X-Game", True, (255, 215, 0))
play_text = font.render("Play", True, (0, 200, 0))
close_text = font.render("Close", True, (220, 0, 0))
title_rect = title_text.get_rect(center = (400, 120))
play_rect = play_text.get_rect(center = (400, 250))
close_rect = close_text.get_rect(center = (400, 350))


x_text = x_font.render("X", True, (255, 255, 255))
win1_text = font.render(
     "Level 1 is complete! Click for Level 2!", True, (255, 255, 255))
win1_rect = win1_text.get_rect(center=(400, 300))
win2_text = font.render(
     "Level 2 is complete! Click for Level 3!", True, (255, 255,255))
win2_rect = win2_text.get_rect(center=(400,300))
win3_text = font.render(
    "Congrats! Click to return to menu!", True, (255, 255, 255)
)
win3_rect = win3_text.get_rect(center=(400,300))

class Projectiles:
    def __init__(self,level):
        starts = {
        2: [
            ((400, 300), (5,-5)),
            ((100, 100), (4,3)),
            ((700, 150), (-3,4)),
            ((400, 500), (5,-3)),

        ],
        3: [
            ((100, 500), (5,-4)),
            ((700, 100), (-4,5)),
            ((150, 300), (6,3)),
            ((200, 150), (-3,-6)),
            ((600, 450), (4, 4)),
          ],
        }
        self.start = starts[level]
        self.reset

    def reset(self):
        self.items = [
            [pygame.math.Vector2(pos), pygame.math.Vector2(vel)]
            for pos, vel in self.start
        ]

    def update(self, mouse_pos):
        for pos, vel in self.items:
            pos += vel
            if pos.x - radius <= 0 or pos.x + radius >= width:
                vel.x *= -1
            if pos.y - radius <= 0 or pos.y + radius >= height:
                vel.y *= -1
            if pos.distance_to(mouse_pos) < radius + Mouse_radius:
                self.reset()
                break

    def draw(self):
        for pos, _ in self.items:
            pygame.draw.circle(screen, (80, 160, 255), pos, radius)


class Moving_X:
    def __init__(self):
        self.start_pos = (400, 300)
        self.start_vel = (3, 2)
        self.reset()
    
    def reset(self):
        self.pos = pygame.math.Vector2(self.start_pos)
        self.vel = pygame.math.Vector2(self.start_vel)
        self.rect = x_text.get_rect(center=self.start_pos)

    def update(self):
        self.pos += self.vel
        half_w = self.rect.width / 2
        half_h = self.rect.height / 2
        if self.pos.x - half_w <= 0 or self.pos.x + half_w >= width:
            self.vel.x *= -1
        if self.pos.y - half_h <= 0 or self.pos.y + half_h >= height:
            self.vel.y *= -1
        self.rect.center = self.pos

    def draw(self):
        screen.blit(x_text, self.rect)


def rand_x():
    rect = x_text.get_rect()
    rect.center = (random.randint(80, 720), random.randint(80, 520))
    return rect

def play_music_fadein(path, fade_time_ms):
    pygame.mixer.music.load(path)
    pygame.mixer.music.play(-1, fade_ms = fade_time_ms)

def main():
    state = "menu"
    running = True
    x_rect = rand_x()
    level2_projectiles = Projectiles(2)
    level3_projectiles = Projectiles(3)
    moving_x = Moving_X()
    play_music_fadein("its-showtime-undertale.mp3", 3000)
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                    if state == "menu":
                         if play_rect.collidepoint(event.pos):
                              play_music_fadein(
                                  "deltarune-rude-buster-by-toby-fox.mp3", 
                                  3000)
                              x_rect = rand_x()
                              state = "Level 1"
                         elif close_rect.collidepoint(event.pos):
                            play_music_fadein("tvturnoff-deltarune.mp3", 3000)
                            running = False
                    elif state == "Level 1":
                        if x_rect.collidepoint(event.pos):
                              play_music_fadein("crowd-cheer-deltarune.mp3",
                                                3000)
                              state = "Level 1 Complete!"
                    elif state == "Level 1 Complete!":
                         x_rect = rand_x()
                         level2_projectiles.reset()
                         state = "Level 2"
                    elif state == "Level 2":
                        if x_rect.collidepoint(event.pos):
                            play_music_fadein("crowd-cheer-deltarune.mp3",
                                              3000)
                            state = "Level 2 Complete!"
                    elif state == "Level 2 Complete!":
                        moving_x.reset()
                        level3_projectiles.reset()
                        state = "Level 3"
                    elif state == "Level 3":
                        if moving_x.rect.collidepoint(event.pos):
                            play_music_fadein("crowd-cheer-deltarune.mp3", 
                                              3000)
                            state = "Level 3 Complete!"
                    elif state == "Level 3 Complete!":
                        play_music_fadein("its-showtime-undertale.mp3", 3000)
                        state = "menu"
        
        mouse_position = pygame.mouse.get_pos()

        if state == "Level 2":
            level2_projectiles.update(mouse_position)
        elif state == "Level 3":
            moving_x.update()
            if level3_projectiles.update(mouse_position):
                moving_x.reset()
        
        screen.fill((30, 30, 30))

        if state == "menu":
            screen.blit(title_text, title_rect)
            screen.blit(play_text, play_rect)
            screen.blit(close_text, close_rect)
        elif state == "Level 1":
            screen.blit(x_text, x_rect)
        elif state == "Level 1 Complete!":
            screen.blit(win1_text, win1_rect)
        elif state == "Level 2":
            screen.blit(x_text, x_rect)
            level2_projectiles.draw()
        elif state == "Level 2 Complete!":
            screen.blit(win2_text, win2_rect)
        elif state == "Level 3":
            moving_x.draw()
            level3_projectiles.draw()
        elif state == "Level 3 Complete!":
            screen.blit(win3_text, win3_rect)


        pygame.draw.circle(screen, 'red', mouse_position, 10)

        pygame.display.flip()
        clock.tick(60)
    
    
    pygame.quit()


if __name__ == "__main__":
    main()
