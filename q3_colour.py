import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

#Vertices and Edges for different shapes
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

#Question 3
cube_surfaces = (
    (0,1,2,3),
    (3,2,7,6),
    (6,7,5,4),
    (4,5,1,0),
    (1,5,7,2),
    (4,0,3,6)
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

#Question 3
pyramid_surfaces = (
    (0,1,2),
    (0,1,3),
    (1,2,3),
    (0,2,3)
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

#Question 3
prism_surfaces = (
    (0,1,2),
    (3,4,5),
    (0,1,4,3),
    (1,2,5,4),
    (2,0,3,5)
)

#Question 3
colours = (
    (1,0,0),   # red
    (0,1,0),   # green
    (0,0,1),   # blue
    (1,1,0),   # yellow
    (1,0,1),   # purple
    (0,1,1)    # cyan
)

#Function for drawing
def drawModel(vertices, edges, surfaces, useColour):
    if useColour:
        #Question 3
        for i, surface in enumerate(surfaces):
            # Decide shape type
            if len(surface) == 4:
                glBegin(GL_QUADS)
            else:
                glBegin(GL_TRIANGLES)

            glColor3fv(colours[i % len(colours)])

            for vertex in surface:
                glVertex3fv(vertices[vertex])
            glEnd()

    glColor3f(1,1,1) #Edges White (Question 3)
    glBegin(GL_LINES)
    for edge in edges: 
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

#main function
def main():
    pygame.init()

    useColour = False

    clock = pygame.time.Clock()

    display = (800,600)
    #create display window
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    #Camera Setup
    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)

    #Move Camera out of the shape
    glTranslatef(0.0, 0.0, -5)

    glEnable(GL_DEPTH_TEST)    
    glDisable(GL_CULL_FACE)
    glDisable(GL_DEPTH_TEST)

    #Question 3: add surfaces
    models = (
        (cube_vertices, cube_edges, cube_surfaces),
        (pyramid_vertices, pyramid_edges, pyramid_surfaces),
        (prism_vertices, prism_edges, prism_surfaces)
    )

    currentModel = 0
    vertices, edges, surfaces = models[currentModel]

    #Translation
    x_move = 0
    y_move = 0
    z_move = 0

    #Game Loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                # Switching between models
                if event.key == pygame.K_SPACE:
                    currentModel = (currentModel + 1) % len(models)
                    vertices, edges, surfaces = models[currentModel]
                    print(f"Switched to model {currentModel}")
                    
                #Question 3: turns on/off
                if event.key == pygame.K_c:
                    useColour = not useColour
                    if useColour:
                        print("Colour ON")
                    else:
                        print("Colour OFF")
                
                #x-axis
                if event.key == pygame.K_d:
                    x_move += 0.2
                if event.key == pygame.K_a:
                    x_move -= 0.2
                
                #y-axis
                if event.key == pygame.K_w:
                    y_move += 0.2
                if event.key == pygame.K_s:
                    y_move -= 0.2
                
                #z-axis
                if event.key == pygame.K_e:
                    z_move += 0.2
                if event.key == pygame.K_q:
                    z_move -= 0.2
        
        #clear screen
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        #reset
        glLoadIdentity()

        #perspective
        gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
        
        #Apply translation
        glTranslatef(x_move, y_move, -5 + z_move)

        #Draw the new current Model    
        drawModel(vertices, edges, surfaces, useColour)

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()