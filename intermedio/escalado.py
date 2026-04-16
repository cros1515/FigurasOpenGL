from OpenGL.GL import *
from OpenGL.GLUT import *

scale = 1.0
direction = 1

def display():
    global scale
    glClear(GL_COLOR_BUFFER_BIT)

    glLoadIdentity()
    glScalef(scale, scale, 1)

    glColor3f(0.0, 0.0, 1.0)

    glBegin(GL_TRIANGLES)
    glVertex2f(0.0, 0.4)
    glVertex2f(-0.4, -0.4)
    glVertex2f(0.4, -0.4)
    glEnd()

    glFlush()

def update(value):
    global scale, direction

    scale += 0.01 * direction

    if scale > 1.5 or scale < 0.5:
        direction *= -1

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Escalado")
glutDisplayFunc(display)
glutTimerFunc(0, update, 0)
glutMainLoop()