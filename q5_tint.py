import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from PIL import Image 
import numpy as np
import os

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

#Question 4: texture coordinates - UV mapping for cube
cube_texcoords = (
    ((0,0), (1,0), (1,1), (0,1)),
    ((0,0), (1,0), (1,1), (0,1)),
    ((0,0), (1,0), (1,1), (0,1)),
    ((0,0), (1,0), (1,1), (0,1)),
    ((0,0), (1,0), (1,1), (0,1)),
    ((0,0), (1,0), (1,1), (0,1))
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

#Question 4: texture coordinates - UV mapping for pyramid
pyramid_texcoords = (
    ((0,0), (1,0), (0.5,1)),
    ((0,0), (1,0), (0.5,1)),
    ((0,0), (1,0), (0.5,1)),
    ((0,0), (1,0), (0.5,1))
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

#Question 4: texture coordinates - UV mapping for prism
prism_texcoords = (
    ((0,0), (1,0), (0.5,1)),
    ((0,0), (1,0), (0.5,1)),
    ((0,0), (1,0), (1,1), (0,1)),
    ((0,0), (1,0), (1,1), (0,1)),
    ((0,0), (1,0), (1,1), (0,1))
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

#Question 4 - Texture Loading Function
def load_texture(image_path):
    img = Image.open(image_path)
    
    if img.mode != 'RGBA':
        img = img.convert('RGBA')
    
    imgWidth, imgHeight = img.size
    
    # Resize to power of 2
    new_width = 1
    new_height = 1
    while new_width < imgWidth:
        new_width <<= 1
    while new_height < imgHeight:
        new_height <<= 1
    
    if new_width != imgWidth or new_height != imgHeight:
        img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    img = img.transpose(Image.FLIP_TOP_BOTTOM)
    imgData = img.tobytes("raw", "RGBA", 0, -1)
    
    textureId = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, textureId)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, new_width, new_height, 0, 
                 GL_RGBA, GL_UNSIGNED_BYTE, imgData)
    
    return textureId

#Question 5 - Draw function with tinted texture support
def drawModel(vertices, edges, surfaces, texcoords, renderMode, textureId):
    
    if renderMode == 1:  # Coloured mode (Q3)
        for i, surface in enumerate(surfaces):
            if len(surface) == 4:
                glBegin(GL_QUADS)
            else:
                glBegin(GL_TRIANGLES)
            
            glColor3fv(colours[i % len(colours)])
            
            for vertex in surface:
                glVertex3fv(vertices[vertex])
            glEnd()
    
    elif renderMode == 2:  # Question 4 - textured 
        glEnable(GL_TEXTURE_2D)
        glBindTexture(GL_TEXTURE_2D, textureId)
        glDisable(GL_LIGHTING)
        
        for i, surface in enumerate(surfaces):
            if len(surface) == 4:
                glBegin(GL_QUADS)
            else:
                glBegin(GL_TRIANGLES)
            
            texCoords = texcoords[i]
            
            for j, vertex in enumerate(surface):
                u, v = texCoords[j]
                glTexCoord2f(u, v)
                glVertex3fv(vertices[vertex])
            glEnd()
        
        glDisable(GL_TEXTURE_2D)


    # Question 5
    
    elif renderMode == 3:  
        glEnable(GL_TEXTURE_2D)
        glBindTexture(GL_TEXTURE_2D, textureId)
        glDisable(GL_LIGHTING)
        
        for i, surface in enumerate(surfaces):
            if len(surface) == 4:
                glBegin(GL_QUADS)
            else:
                glBegin(GL_TRIANGLES)
            
            texCoords = texcoords[i]
            
            # Apply colour tint per face 
            glColor3fv(colours[i % len(colours)])  # Question 5
            
            for j, vertex in enumerate(surface):
                u, v = texCoords[j]
                glTexCoord2f(u, v)
                glVertex3fv(vertices[vertex])
            glEnd()
        
        glDisable(GL_TEXTURE_2D)
    
    # Draw edges (always white)
    glColor3f(1, 1, 1)
    glDisable(GL_TEXTURE_2D)
    glBegin(GL_LINES)
    for edge in edges: 
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

#main function
def main():
    pygame.init()
    
    # Create display window
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    
    # Camera Setup
    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5)
    
    # Working OpenGL settings
    glEnable(GL_DEPTH_TEST)
    glDisable(GL_CULL_FACE)
    glDisable(GL_DEPTH_TEST)
    
    # Render mode: 
    # 0 = wireframe, 1 = coloured, 2 = textured, 3 = tinted textured
    renderMode = 0
    
    # Load texture
    textureId = None
    
    # Try your specific file
    specific_file = "paint-texture.jpg"
    if os.path.exists(specific_file):
        try:
            print(f"Attempting to load {specific_file}...")
            textureId = load_texture(specific_file)
            print(f"✓ Successfully loaded {specific_file}")
        except Exception as e:
            print(f"Could not load {specific_file}: {e}")
            textureId = None
    
    # If not loaded, try any image file
    if textureId is None:
        for file in os.listdir('.'):
            if file.lower().endswith(('.jpg', '.png', '.jpeg', '.bmp', '.gif')):
                if file != specific_file:
                    try:
                        print(f"Attempting to load {file}...")
                        textureId = load_texture(file)
                        print(f"✓ Successfully loaded {file}")
                        break
                    except Exception as e:
                        print(f"Could not load {file}: {e}")
                        continue
    
    # Create checkerboard texture if no file loaded
    if textureId is None:
        print("Creating checkerboard texture...")
        size = 512
        img_data = np.zeros((size, size, 3), dtype=np.uint8)
        for i in range(size):
            for j in range(size):
                if (i // 64 + j // 64) % 2 == 0:
                    img_data[i, j] = [255, 255, 255]
                else:
                    img_data[i, j] = [0, 0, 0]
        
        textureId = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, textureId)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, size, size, 0, GL_RGB, GL_UNSIGNED_BYTE, img_data)
        print("✓ Checkerboard texture created")
    
    clock = pygame.time.Clock()
    
    # Models with texture coordinates
    models = (
        (cube_vertices, cube_edges, cube_surfaces, cube_texcoords),
        (pyramid_vertices, pyramid_edges, pyramid_surfaces, pyramid_texcoords),
        (prism_vertices, prism_edges, prism_surfaces, prism_texcoords)
    )
    
    currentModel = 0
    vertices, edges, surfaces, texcoords = models[currentModel]
    
    # Translation variables
    x_move = 0
    y_move = 0
    z_move = 0
    
    print("\n" + "="*50)
    print("CONTROLS:")
    print("C - Toggle Coloured ON/OFF (Wireframe <-> Coloured)")
    print("T - Cycle modes: Wireframe -> Coloured -> Textured -> Tinted")
    print("SPACE - Cycle models (Cube/Pyramid/Prism)")
    print("W/A/S/D - Move X/Y axes")
    print("Q/E - Move Z axis")
    print("="*50 + "\n")
    
    # Game Loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    currentModel = (currentModel + 1) % len(models)
                    vertices, edges, surfaces, texcoords = models[currentModel]
                    print(f"Switched to model {currentModel}")
                
                # T key cycles through all 4 modes
                if event.key == pygame.K_t:
                    renderMode = (renderMode + 1) % 4  # Question 5
                    modes = ["Wireframe", "Coloured", "Textured", "Tinted"]  # Question 5
                    print(f"Mode: {modes[renderMode]}")
                
                # C key toggles between Wireframe and Coloured (Q3 behaviour)
                if event.key == pygame.K_c:
                    if renderMode == 1:
                        renderMode = 0
                        print("Mode: Wireframe")
                    else:
                        renderMode = 1
                        print("Mode: Coloured")
                
                # Translation
                if event.key == pygame.K_d:
                    x_move += 0.2
                if event.key == pygame.K_a:
                    x_move -= 0.2
                if event.key == pygame.K_w:
                    y_move += 0.2
                if event.key == pygame.K_s:
                    y_move -= 0.2
                if event.key == pygame.K_e:
                    z_move += 0.2
                if event.key == pygame.K_q:
                    z_move -= 0.2
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
        glTranslatef(x_move, y_move, -5 + z_move)
        
        drawModel(vertices, edges, surfaces, texcoords, renderMode, textureId)
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()