from OpenGL.GL import *
from OpenGL.GLUT import *

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(0.0, 1.0, 0.0)

    glBegin(GL_TRIANGLES)
    # Triángulo 1
    glVertex2f(-0.5, 0.5)
    glVertex2f(-0.5, -0.5)
    glVertex2f(0.5, -0.5)

    # Triángulo 2
    glVertex2f(-0.5, 0.5)
    glVertex2f(0.5, -0.5)
    glVertex2f(0.5, 0.5)
    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Cuadrado")
glutDisplayFunc(display)
glutMainLoop()