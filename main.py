import pygame
import math

# ---------------------------------------------------
# 3x3 MATRIX OPERATIONS
# ---------------------------------------------------

def mat_mul(A, B):
    """Multiply two 3x3 matrices."""
    result = [[0,0,0],[0,0,0],[0,0,0]]
    for i in range(3):
        for j in range(3):
            result[i][j] = (
                A[i][0]*B[0][j] +
                A[i][1]*B[1][j] +
                A[i][2]*B[2][j]
            )
    return result

def apply_matrix(M, x, y):
    """Apply 3x3 matrix to point (x,y)."""
    nx = M[0][0]*x + M[0][1]*y + M[0][2]*1
    ny = M[1][0]*x + M[1][1]*y + M[1][2]*1
    return (nx, ny)

# ---------------------------------------------------
# TRANSFORMATION MATRICES
# ---------------------------------------------------

def translation_matrix(tx, ty):
    return [
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ]

def rotation_matrix(angle):
    c = math.cos(angle)
    s = math.sin(angle)
    return [
        [c, -s, 0],
        [s,  c, 0],
        [0,  0, 1]
    ]

def scale_matrix(s):
    return [
        [s, 0, 0],
        [0, s, 0],
        [0, 0, 1]
    ]

# ---------------------------------------------------
# GAME SETUP
# ---------------------------------------------------

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Homogeneous Matrix Transform (No NumPy)")
clock = pygame.time.Clock()

# Triangle in model space
triangle = [
    (-50, -40),
    ( 50, -40),
    (  0,  60)
]

# Transformation parameters
tx, ty = 0, 0
angle = 0
scale = 1.0

center_x = 400
center_y = 300

running = True

# ---------------------------------------------------
# GAME LOOP
# ---------------------------------------------------

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Translate
    if keys[pygame.K_LEFT]:  tx -= 200 * dt
    if keys[pygame.K_RIGHT]: tx += 200 * dt
    if keys[pygame.K_UP]:    ty -= 200 * dt
    if keys[pygame.K_DOWN]:  ty += 200 * dt

    # Rotate
    if keys[pygame.K_q]: angle += 2 * dt
    if keys[pygame.K_e]: angle -= 2 * dt

    # Scale
    if keys[pygame.K_w]: scale += 0.5 * dt
    if keys[pygame.K_s]: scale = max(0.1, scale - 0.5 * dt)

    # ---------------------------------------------------
    # BUILD HOMOGENEOUS TRANSFORMATION MATRIX
    # Order: Scale → Rotate → Translate
    # M = T * R * S
    # ---------------------------------------------------

    S = scale_matrix(scale)
    R = rotation_matrix(angle)
    T = translation_matrix(tx, ty)

    temp = mat_mul(R, S)   # R*S
    M = mat_mul(T, temp)   # T*(R*S)

    # Final placement matrix: move model to screen center
    M_center = translation_matrix(center_x, center_y)
    final_M = mat_mul(M_center, M)

    # ---------------------------------------------------
    # APPLY TRANSFORM TO TRIANGLE
    # ---------------------------------------------------

    transformed = []
    for x, y in triangle:
        transformed.append(apply_matrix(final_M, x, y))

    # ---------------------------------------------------
    # DRAW
    # ---------------------------------------------------

    screen.fill((30, 30, 30))

    pygame.draw.polygon(screen, (0,200,200), transformed)

    pygame.display.update()

pygame.quit()
