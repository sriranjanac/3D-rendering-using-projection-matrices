''' 3D  RENDERING OF TRIANGULAR PRISM USING PROJECTION MATRIX '''

# Importing libraries
import pygame
import numpy as np
from math import *

# Defining the colours
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)

# Setting up the screen properties
WIDTH, HEIGHT = 800, 600    
pygame.display.set_caption("3D RENDERING IN PYGAME !")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
scale = 100
circle_pos = [WIDTH / 2, HEIGHT / 2]
angle = 0

# Define the vertices of the triangular prism
points = []
points = [
    np.array([1, -1/np.sqrt(3), 1]),    # Vertex 1
    np.array([1, -1/np.sqrt(3), -1]),   # Vertex 2
    np.array([-1, -1/np.sqrt(3), 1]),   # Vertex 3
    np.array([-1, -1/np.sqrt(3), -1]),  # Vertex 4
    np.array([0, 2/np.sqrt(3), 1]),     # Vertex 5
    np.array([0, 2/np.sqrt(3), -1])     # Vertex 6
]

# A function to connect any two vertices of the rendered shape
def connect_vertices(i, j, points):
    pygame.draw.line(
        screen, WHITE, (points[i][0], points[i][1]), (points[j][0], points[j][1]), 5
    )


# Defining the projection matrix
projection_matrix = np.matrix([
    [1, 0, 0],
    [0, 1, 0]
])

# Defining the projected points
projected_points = [
    [n, n] for n in range(len(points))
]

# Main loop 
clock = pygame.time.Clock()  
while True:  

    clock.tick(60)  
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()

    # Defining the rotation matrices in x,y,z directions
    rotation_z = np.matrix([
        [cos(angle), -sin(angle), 0],
        [sin(angle), cos(angle), 0],
        [0, 0, 1],
    ])

    rotation_y = np.matrix([
        [cos(angle), 0, sin(angle)],
        [0, 1, 0],
        [-sin(angle), 0, cos(angle)],
    ])

    rotation_x = np.matrix([
        [1, 0, 0],
        [0, cos(angle), -sin(angle)],
        [0, sin(angle), cos(angle)],
    ])
    angle += 0.0008
    screen.fill(BLACK)

    # Rendering the 3D triangular prism in 2D screen
    i = 0
    for point in points:
        rotated2d = np.dot(rotation_z, point.reshape((3, 1)))
        rotated2d = np.dot(rotation_y, rotated2d)
        rotated2d = np.dot(rotation_x, rotated2d)

        projected2d = np.dot(projection_matrix, rotated2d)

        x = int(projected2d[0][0] * scale) + circle_pos[0]
        y = int(projected2d[1][0] * scale) + circle_pos[1]

        projected_points[i] = [x, y]
        pygame.draw.circle(screen, GREEN, (x, y), 7)
        i += 1

        '''
        Connecting the vertices of the triangular prism 

        '''
        
        # Front triangle face
        connect_vertices(1, 3, projected_points)
        connect_vertices(1, 5, projected_points)
        connect_vertices(5, 3, projected_points)

        # Back triangle face 
        connect_vertices(0, 2, projected_points)
        connect_vertices(0, 4, projected_points)
        connect_vertices(2, 4, projected_points)

        # Connecting edges between triangular face 
        connect_vertices(2, 3, projected_points)
        connect_vertices(5, 4, projected_points)
        connect_vertices(1, 0, projected_points)

    pygame.display.update()


   
   
    
    





    
    
    




