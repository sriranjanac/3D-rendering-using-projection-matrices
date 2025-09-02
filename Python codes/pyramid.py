''' 3D  RENDERING OF PYRAMID USING PROJECTION MATRIX '''

# Importing libraries 
import pygame
import numpy as np
from math import *

# Defining the colours 
RED= (255, 0, 0)
GREEN= (0, 255 , 0)
BLUE =(0, 0 , 255)
WHITE= (255, 255, 255)
BLACK= (0, 0, 0)
YELLOW= (255, 255, 0)
ORANGE= (255, 140, 0)

# Setting up the screen properties 
WIDTH, HEIGHT = 800, 600
pygame.display.set_caption("3D projection in pygame!")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
scale = 100
circle_pos = [WIDTH/2, HEIGHT/2]  
angle = 0

# Defining the vertices of the pyramid
points = []
points.append(np.array([-1, -1, 1]))   # Base vertex 1
points.append(np.array([1, -1, 1]))    # Base vertex 2
points.append(np.array([1, 1, 1]))     # Base vertex 3
points.append(np.array([-1, 1, 1]))    # Base vertex 4
points.append(np.array([0, 0, 2]))     # Apex vertex

# Defining the projection matrix
projection_matrix = np.matrix([
    [1, 0, 0],
    [0, 1, 0]
])

# Defining the projected points
projected_points = [
    [n, n] for n in range(len(points))
]

# A function to connect any two vertices of the rendered shape
def connect_points(i, j, points):
    pygame.draw.line(
        screen, WHITE, (points[i][0], points[i][1]), (points[j][0], points[j][1]),5)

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


    # 3D Rendering of Pyramid 
    i = 0
    for point in points:
        rotated2d = np.dot(rotation_z, point.reshape((3, 1)))
        rotated2d = np.dot(rotation_y, rotated2d)
        rotated2d = np.dot(rotation_x, rotated2d)

        projected2d = np.dot(projection_matrix, rotated2d)

        x = int(projected2d[0][0] * scale) + circle_pos[0]
        y = int(projected2d[1][0] * scale) + circle_pos[1]

        projected_points[i] = [x, y]
        pygame.draw.circle(screen, ORANGE, (x, y), 8)
        i += 1

        '''
        Connecting the vertices of the pyramid

        '''

    for p in range(4):
        connect_points(p, (p+1) % 4, projected_points)
        connect_points(p, 4, projected_points) 
        connect_points(p, (p+1) % 4, projected_points)
        connect_points(4, p, projected_points)  

    pygame.display.update()

