import pygame
import sys
import random
import math
from datetime import datetime, date

pygame.init()
screen = pygame.display.set_mode((500,500))
clock = pygame.time.Clock()

#def base6converter(n):
    #if n == 0:
        #return "0"
    #digits = []
    #while n > 0:
        # Get the remainder, which represents the digit in base 6
        #digits.append(str(n % 6))
        # Floor divide by 6 to shift to the next position
        #n = n // 6
        # Reverse the list and join to get the correct order
    #return "".join(digits[::-1])
def arabic_to_eridian (number):
    arabic =  [6, 5, 4, 3, 2, 1, 0]
    eridian = ["I","∀", "+", "λ", "V", "I", ""]
    eridian_num = ""
    i = 0
    while number > 0:
        for _ in range(number // arabic[i]):
            eridian_num += eridian[i]
            number -= arabic[i]
        i += 1
    return eridian_num

#Eridian conversion key
#er-day        = 5.1 hours = 306     minutes =    18360 seconds
#er-hour                   =  51     minutes =     3060 seconds
#er-hexaminute             = 8.5     minutes =      510 seconds
#er-minute                 = 1.41666 minutes =       85 seconds
#er-hexasec                                  = 14.16666 seconds

#variable graveyard
daysMins      = 306
hoursMins     = 51
hxminsMins    = 8.5
minsMins      = 8.5/6
hxsecsMins    = 8.5/36
secsMins      = 8.5/216
ROCK          = (200,100,50)
BLACK         = (0, 0, 0)
WHITE         = (255,255,255)
font          = pygame.font.SysFont("segoeuisymbol", 36)

#clock running loop
running = True
while running:
    screen.fill(BLACK)

    #variable graveyard two electric boogaloo
    yr            = datetime.now().year
    mo            = datetime.now().month
    dy            = datetime.now().day
    hr            = datetime.now().hour
    min           = datetime.now().minute
    sec           = datetime.now().second
    dayOne        = math.trunc(((2026)*525600)+(3*43800)+(20*1440))
    currentTime   = ((yr*525600)+(mo*43800)+(dy*1440)+(hr*60)+(min)+(sec/60)) 
    timeElapsed   = (currentTime - dayOne)
    dyEr          = math.trunc(( timeElapsed      /daysMins))
    hrEr          = math.trunc(((timeElapsed-(dyEr*daysMins))     /hoursMins))
    hxmin         = math.trunc(((timeElapsed-(dyEr*daysMins)-(hrEr*hoursMins))      /hxminsMins))
    minEr         = math.trunc(((timeElapsed-(dyEr*daysMins)-(hrEr*hoursMins)-(hxmin*hxminsMins))      /(minsMins)))
    hxsec         = math.trunc(((timeElapsed-(dyEr*daysMins)-(hrEr*hoursMins)-(hxmin*hxminsMins)-(minEr*(minsMins)))      /(hxsecsMins)))
    secEr         = math.trunc(((timeElapsed-(dyEr*daysMins)-(hrEr*hoursMins)-(hxmin*hxminsMins)-(minEr*(minsMins))-(hxsec*(hxsecsMins)))/(secsMins)))

    #clock body
    #hour hand
    pygame.draw.rect(screen, ROCK, [100, 100, 100, 50], width=0, border_radius=0)
    #hexamin hand
    pygame.draw.rect(screen, ROCK, [100, 160, 100, 50], width=0, border_radius=0)
    #minute hand
    pygame.draw.rect(screen, ROCK, [100, 220, 100, 50], width=0, border_radius=0)
    #hexasec hand
    pygame.draw.rect(screen, ROCK, [100, 280, 100, 50], width=0, border_radius=0)
    #second hand
    pygame.draw.rect(screen, ROCK, [100, 340, 100, 50], width=0, border_radius=0)

    #day text
    #daySurface         = font.render(str(dyEr), True, WHITE)
    #dayRect            = daySurface.get_rect()
    #dayRect.center     = (150, 70)

    #hour text
    hourSurface        = font.render(str(hrEr), True, WHITE)   
    hourRect           = hourSurface.get_rect()
    hourRect.center    = (150, 125)

    #hexamin text
    hexaminSurface     = font.render(str(hxmin), True, WHITE)
    hexaminRect        = hexaminSurface.get_rect()
    hexaminRect.center = (150, 185)

    #minute text
    minuteSurface      = font.render(str(minEr), True, WHITE)
    minuteRect         = minuteSurface.get_rect()
    minuteRect.center  = (150, 245)

    #hexasec text
    hexasecSurface     = font.render(str(hxsec), True, WHITE)
    hexasecRect        = hexasecSurface.get_rect()
    hexasecRect.center = (150, 305)

    #second text
    secondSurface      = font.render(str(secEr), True, WHITE)
    secondRect         = secondSurface.get_rect()
    secondRect.center  = (150, 365)

    #screen.blit(daySurface, dayRect)
    screen.blit(hourSurface, hourRect)
    screen.blit(hexaminSurface, hexaminRect)
    screen.blit(minuteSurface, minuteRect)
    screen.blit(hexasecSurface, hexasecRect)
    screen.blit(secondSurface, secondRect)

    dyEr          = arabic_to_eridian(int(dyEr))
    hrEr          = arabic_to_eridian(hrEr)
    hxmin         = arabic_to_eridian(hxmin)
    minEr         = arabic_to_eridian(minEr)
    hxsec         = arabic_to_eridian(hxsec)
    secEr         = arabic_to_eridian(secEr)

    #clock body
    #hour hand
    pygame.draw.rect(screen, ROCK, [250, 100, 100, 50], width=0, border_radius=0)
    #hexamin hand
    pygame.draw.rect(screen, ROCK, [250, 160, 100, 50], width=0, border_radius=0)
    #minute hand
    pygame.draw.rect(screen, ROCK, [250, 220, 100, 50], width=0, border_radius=0)
    #hexasec hand
    pygame.draw.rect(screen, ROCK, [250, 280, 100, 50], width=0, border_radius=0)
    #second hand
    pygame.draw.rect(screen, ROCK, [250, 340, 100, 50], width=0, border_radius=0)
    #clock text
    #time text

    #day text
    #daySurfaceEr         = font.render(str(dyEr), True, WHITE)
    #dayRectEr            = daySurface.get_rect()
    #dayRectEr.center     = (300, 70)

    #hour text
    hourSurfaceEr        = font.render(str(hrEr), True, WHITE)   
    hourRectEr           = hourSurfaceEr.get_rect()
    hourRectEr.center    = (300, 125)

    #hexamin text
    hexaminSurfaceEr     = font.render(str(hxmin), True, WHITE)
    hexaminRectEr        = hexaminSurfaceEr.get_rect()
    hexaminRectEr.center = (300, 185)

    #minute text
    minuteSurfaceEr      = font.render(str(minEr), True, WHITE)
    minuteRectEr         = minuteSurfaceEr.get_rect()
    minuteRectEr.center  = (300, 245)

    #hexasec text
    hexasecSurfaceEr     = font.render(str(hxsec), True, WHITE)
    hexasecRectEr        = hexasecSurfaceEr.get_rect()
    hexasecRectEr.center = (300, 305)

    #second text
    secondSurfaceEr      = font.render(str(secEr), True, WHITE)
    secondRectEr         = secondSurfaceEr.get_rect()
    secondRectEr.center  = (300, 365)

    #screen.blit(daySurfaceEr, dayRectEr)
    screen.blit(hourSurfaceEr, hourRectEr)
    screen.blit(hexaminSurfaceEr, hexaminRectEr)
    screen.blit(minuteSurfaceEr, minuteRectEr)
    screen.blit(hexasecSurfaceEr, hexasecRectEr)
    screen.blit(secondSurfaceEr, secondRectEr)

    pygame.display.flip()

    clock.tick(85)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False