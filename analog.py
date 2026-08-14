import pygame
import math
import time



pygame.init()

size = 500
display = pygame.display.set_mode((size, size))
pygame.display.set_caption("ANALOG CLOCK")

black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)

center = (size // 2, size // 2)
radius = size // 2 - 5
font_size = 40
clock_font = pygame.font.SysFont('Default', font_size)



def draw_mark(angle, length, color, width=1, mark_length=10):
    x1 = center[0] + (length - mark_length) * math.cos(math.radians(angle))
    y1 = center[1] - (length - mark_length) * math.sin(math.radians(angle))
    x2 = center[0] + length * math.cos(math.radians(angle))
    y2 = center[1] - length * math.sin(math.radians(angle))
    pygame.draw.line(display, color, (x1, y1), (x2, y2), width)


def draw_hand(angle, length, color, width=1, offset=10):
    x1 = center[0] - offset * math.cos(math.radians(angle))
    y1 = center[1] + offset * math.sin(math.radians(angle))
    x2 = center[0] + (length - offset) * math.cos(math.radians(angle))
    y2 = center[1] - (length - offset) * math.sin(math.radians(angle))
    pygame.draw.line(display, color, (x1, y1), (x2, y2), width)





nai = True
while nai:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            nai = False

    display.fill(white)
    pygame.draw.circle(display, black, center, radius, 4)

    for i in range(60):
        angle = 90 - (i * 360 / 60)
        if i % 5 == 0:
            draw_mark(angle, radius - 2, black, width=4, mark_length=15)
        else:
            draw_mark(angle, radius - 2, black, width=1, mark_length=10)
    for num in range(1, 13):
        angle = math.radians(90 - (num * 360 / 12))
        text = clock_font.render(str(num), True, black)
        text_rect = text.get_rect(center=(center[0] + math.cos(angle) * (radius - 40), center[1] - math.sin(angle) * (radius - 40)))
        display.blit(text, text_rect)

    current_time = time.localtime()
    hours = current_time.tm_hour % 12
    minutes = current_time.tm_min
    seconds = current_time.tm_sec
    hour_angle = 90 - (360 * (hours + minutes / 60) / 12)
    minute_angle = 90 - (360 * minutes / 60)
    second_angle = 90 - (360 * seconds / 60)

    draw_hand(hour_angle, radius * 0.5, black, 6)
    draw_hand(minute_angle, radius * 0.8, black, 4, 20)
    draw_hand(second_angle, radius * 0.9, red, 2, 40)

    pygame.display.update()
    pygame.time.Clock().tick(15)




pygame.quit()