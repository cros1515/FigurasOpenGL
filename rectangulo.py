from OpenGL.GL import *
from OpenGL.GLUT import *

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(0.0, 0.0, 1.0)

    glBegin(GL_TRIANGLES)
    glVertex2f(-0.7, 0.4)
    glVertex2f(-0.7, -0.4)
    glVertex2f(0.7, -0.4)

    glVertex2f(-0.7, 0.4)
    glVertex2f(0.7, -0.4)
    glVertex2f(0.7, 0.4)
    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Rectangulo")
glutDisplayFunc(display)
glutMainLoop()