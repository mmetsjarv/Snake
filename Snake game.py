import pygame
import random

# Käivitab pygame mooduli
pygame.init()

# Värvide defineerimine RGB kujul
white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

# Mänguakna mõõtmed
dis_width = 600
dis_height = 400

# Loob mänguakna
dis = pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption('Snake Game - Metsjärv')

# Mängu kiiruse kontrollimiseks
clock = pygame.time.Clock()

# Mao ühe ruudu suurus ja liikumiskiirus
snake_block = 10
snake_speed = 15

# Tekstide fondid
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

# Kõrgeim punktisumma
high_score = 0


# Kuvab hetke punktisumma ja rekordi
def Your_score(score, high_score):
    value = score_font.render(
        "Score: " + str(score) + "  High Score: " + str(high_score),
        True,
        yellow
    )
    dis.blit(value, [0, 0])


# Joonistab mao ekraanile
def our_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(dis, black,
                         [x[0], x[1], snake_block, snake_block])


# Kuvab ekraanile sõnumi
def message(msg, color):
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, [dis_width / 6, dis_height / 3])


# Peamine mängutsükkel
def gameLoop():
    global high_score

    # Muutujad mängu lõpetamiseks
    game_over = False
    game_close = False

    # Mao alguskoht
    x1 = dis_width / 2
    y1 = dis_height / 2

    # Mao liikumise muutujad
    x1_change = 0
    y1_change = 0

    # Mao kehaosade nimekiri
    snake_List = []

    # Mao algpikkus
    Length_of_snake = 1

    # Algne punktisumma
    score = 0

    # Toidu juhuslik asukoht
    foodx = round(random.randrange(
        0, dis_width - snake_block) / 10.0) * 10.0
    foody = round(random.randrange(
        0, dis_height - snake_block) / 10.0) * 10.0

    # Mäng töötab seni, kuni game_over muutub True väärtuseks
    while not game_over:

        # Kui mängija kaotab
        while game_close:
            dis.fill(blue)
            message("You Lost! Press C-Play Again or Q-Quit", red)
            Your_score(score, high_score)
            pygame.display.update()

            # Kontrollib klahvivajutusi
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:

                    # Q lõpetab mängu
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False

                    # C alustab uut mängu
                    if event.key == pygame.K_c:
                        gameLoop()

        # Sündmuste kontroll
        for event in pygame.event.get():

            # Akna sulgemine
            if event.type == pygame.QUIT:
                game_over = True

            # Nooleklahvidega liikumine
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    x1_change = -snake_block
                    y1_change = 0

                elif event.key == pygame.K_RIGHT:
                    x1_change = snake_block
                    y1_change = 0

                elif event.key == pygame.K_UP:
                    y1_change = -snake_block
                    x1_change = 0

                elif event.key == pygame.K_DOWN:
                    y1_change = snake_block
                    x1_change = 0

        # Kontrollib, kas madu läks ekraanist välja
        if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0:
            game_close = True

        # Uuendab mao asukohta
        x1 += x1_change
        y1 += y1_change

        # Täidab tausta sinise värviga
        dis.fill(blue)

        # Joonistab toidu
        pygame.draw.rect(
            dis,
            green,
            [foodx, foody, snake_block, snake_block]
        )

        # Lisab mao pea nimekirja
        snake_Head = [x1, y1]
        snake_List.append(snake_Head)

        # Kui mao pikkus ületatakse, eemaldatakse saba viimane osa
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        # Kontrollib, kas madu sõitis iseendale otsa
        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        # Joonistab mao ja punktid
        our_snake(snake_block, snake_List)
        Your_score(score, high_score)

        # Uuendab ekraani
        pygame.display.update()

        # Kui madu sööb toidu ära
        if x1 == foodx and y1 == foody:

            # Loob uue toidu asukoha
            foodx = round(random.randrange(
                0, dis_width - snake_block) / 10.0) * 10.0
            foody = round(random.randrange(
                0, dis_height - snake_block) / 10.0) * 10.0

            # Suurendab mao pikkust
            Length_of_snake += 1

            # Lisab 10 punkti
            score += 10

            # Uuendab rekordit
            if score > high_score:
                high_score = score

        # Kontrollib mängu kiirust
        clock.tick(snake_speed)

    # Sulgeb pygame'i
    pygame.quit()
    quit()


# Käivitab mängu
gameLoop()