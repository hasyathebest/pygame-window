import pygame

pygame.init()

screen=pygame.display.set_mode((700,600))
imjload=pygame.image.load("man.jpg")
image=pygame.transform.scale(imjload, (400, 450))
font=pygame.font.SysFont("Arial", 36)
textsurface=font.render("Hello this is THE MAN", True, (255,255,255))
done=False

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    screen.blit(image, (100, 100))
    screen.blit(textsurface, (50,50))
    pygame.display.flip()
        

