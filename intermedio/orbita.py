from OpenGL.GL import *
from OpenGL.GLUT import *
from math import cos, sin

angle = 0

def display():
    global angle
    glClear(GL_COLOR_BUFFER_BIT)

    x = 0.5 * cos(angle)
    y = 0.5 * sin(angle)

    glLoadIdentity()
    glTranslatef(x, y, 0)

    glColor3f(1.0, 1.0, 0.0)

    glBegin(GL_TRIANGLES)
    glVertex2f(0.0, 0.2)
    glVertex2f(-0.2, -0.2)
    glVertex2f(0.2, -0.2)
    glEnd()

    glFlush()

def update(value):
    global angle
    angle += 0.05

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Orbita")
glutDisplayFunc(display)
glutTimerFunc(0, update, 0)
glutMainLoop()