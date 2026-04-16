from OpenGL.GL import *
from OpenGL.GLUT import *

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(1.0, 1.0, 1.0)
    glLineWidth(3.0)

    glBegin(GL_LINES)
    glVertex2f(-0.8, 0.0)
    glVertex2f(0.8, 0.0)
    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Linea")
glutDisplayFunc(display)
glutMainLoop()