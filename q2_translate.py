import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

#Vertices and Edges for  different shapes
cube_vertices = (
    (1, -1, -1),
    (1, 1, -1),
    (-1, 1, -1),
    (-1, -1, -1),
    (1, -1, 1),
    (1, 1, 1),
    (-1, -1, 1),
    (-1, 1, 1)
)

cube_edges = (
    (0,1),
    (0,3),
    (0,4),
    (2,1),
    (2,3),
    (2,7),
    (6,3),
    (6,4),
    (6,7),
    (5,1),
    (5,4),
    (5,7)
)

pyramid_vertices =(
   (1, -1, 1),
   (-1, -1, 1),
   (0, -1, -1),
   (1, 1, 0.5),
)

pyramid_edges =(
   (0,1),
   (0,2),
   (0,3),
   (2,1),
   (2,3),
   (3,1),
)

prism_vertices =(
   (-1, -1, 1),
   (1, -1, 1),
   (0, 1, 1),
   (-1, -1, -1),
   (1, -1, -1),
   (0, 1, -1),
)

prism_edges =(
   (0,1),
   (0,2),
   (1,2),
   (3,4),
   (3,5),
   (4,5),
   (0,3),
   (1,4),
   (2,5),
)

#Function for drawing
def drawModel(vertices, edges):
    glBegin(GL_LINES)
    for edge in edges: 
        for vertex in edge:
            #gets the coordinates of vertex
            glVertex3fv(vertices[vertex])
    glEnd()

#main function
def main():
    pygame.init()
    clock = pygame.time.Clock()
    display = (800,600)
    #create display windo
    pygame.display.set_mode(display,DOUBLEBUF | OPENGL)
    #Camera Setup
    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)

    #Move Camera out of the shape
    glTranslatef(0.0,0.0,-5)

    models = (
        (cube_vertices, cube_edges),
        (pyramid_vertices, pyramid_edges),
        (prism_vertices, prism_edges)
    )

    currentModel =  0
    vertices, edges = models[currentModel]

    #Translation- Question 4
    x_move =0
    y_move = 0
    z_move = 0




    #Game Loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                # switch models
                if event.key == pygame.K_SPACE:
                    currentModel = (currentModel +1)% len(models)
                    vertices, edges = models[currentModel]
                    
                
                #x-axis (Question 4)
                if event.key == pygame.K_d:
                    x_move += 0.2
                if event.key == pygame.K_a:
                    x_move -= 0.2
                
                #y-axis (Question 4)
                if event.key == pygame.K_w:
                    y_move += 0.2
                if event.key == pygame.K_s:
                    y_move -= 0.2
                
                #z-axis (Question 4)
                if event.key == pygame.K_e:
                    z_move += 0.2
                if event.key == pygame.K_q:
                    z_move -= 0.2
        
        #clear screen
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        #reset
        glLoadIdentity()
        gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
        
        #Apply translation
        glTranslate(x_move, y_move, -5 + z_move)

        #Draw the new current Model    
        drawModel(vertices, edges)

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()