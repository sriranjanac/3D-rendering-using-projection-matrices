''' 3D  RENDERING OF DODECAHEDRON USING PROJECTION MATRIX '''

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


# Define the vertices of the dodecahedron
points = []  
# Define the coordinates
phi = (1 + np.sqrt(5)) / 2  # Golden ratio

points = np.array([
    [ 1,  1,  1],
    [ 1,  1, -1],
    [ 1, -1,  1],
    [ 1, -1, -1],
    [-1,  1,  1],
    [-1,  1, -1],
    [-1, -1,  1],
    [-1, -1, -1],
    [ 0,  phi, 1/phi],
    [ 0,  phi,-1/phi],
    [ 0, -phi, 1/phi],
    [ 0, -phi,-1/phi],
    [ phi, 1/phi, 0],
    [ phi,-1/phi, 0],
    [-phi, 1/phi, 0],
    [-phi,-1/phi, 0],
    [ 1/phi, 0,  phi],
    [ 1/phi, 0, -phi],
    [-1/phi, 0,  phi],
    [-1/phi, 0, -phi]
])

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
    angle += 0.0009

    screen.fill(BLACK)
    # Rendering the 3D Dodecahedron in 2D screen
    i = 0
    for point in points:
        rotated2d = np.dot(rotation_z, point.reshape((3, 1)))
        rotated2d = np.dot(rotation_y, rotated2d)
        rotated2d = np.dot(rotation_x, rotated2d)

        projected2d = np.dot(projection_matrix, rotated2d)

        x = int(projected2d[0][0] * scale) + circle_pos[0]
        y = int(projected2d[1][0] * scale) + circle_pos[1]

        projected_points[i] = [x, y]
        pygame.draw.circle(screen, GREEN, (x, y), 8)
        i += 1

        '''
        Connecting the vertices of the dodecahedron

        '''
        # Pentagonal face 1  - top 
        connect_vertices(10, 6, projected_points)
        connect_vertices(6, 18, projected_points)
        connect_vertices(18, 16, projected_points)
        connect_vertices(16, 2, projected_points)
        connect_vertices(2, 10, projected_points)

        # Pentagonal face 2 - top front 
        connect_vertices(11, 7, projected_points)
        connect_vertices(7, 19, projected_points)
        connect_vertices(19, 17, projected_points)
        connect_vertices(17, 3, projected_points)
        connect_vertices(3, 11, projected_points)

        # Pentagonal face 3 - connector - top rigt 
        connect_vertices(10, 11, projected_points)
        connect_vertices(3, 13, projected_points)
        connect_vertices(13, 2, projected_points)

        # Pentagonal face 4 - connector - top left 
        connect_vertices(6, 15, projected_points)
        connect_vertices(15, 7, projected_points)

        # Pentagonal face 5 - Bottom 
        connect_vertices(18, 16, projected_points)
        connect_vertices(16, 0, projected_points)
        connect_vertices(0, 8, projected_points)
        connect_vertices(8, 4, projected_points)
        connect_vertices(4, 18, projected_points)

        # Pentagonal face 6 - Bottom front
        connect_vertices(19, 17, projected_points)
        connect_vertices(17, 1, projected_points)
        connect_vertices(1, 9, projected_points)
        connect_vertices(9, 5, projected_points)
        connect_vertices(5, 19, projected_points)

        # Pentagonal face 7 - connector - bottom front right
        connect_vertices(0, 12, projected_points)
        connect_vertices(12, 13, projected_points)
        connect_vertices(12, 1, projected_points)

        # Pentagonal face 8 - connector - bottom face 
        connect_vertices(8, 9, projected_points)

        # Pentagonal face 7 - connector - bottom front left 
        connect_vertices(5, 14, projected_points)
        connect_vertices(14, 15, projected_points)
        connect_vertices(14, 4, projected_points)
        

    pygame.display.update()
