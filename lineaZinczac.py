from OpenGL.GL import *
from OpenGL.GLUT import *

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(1.0, 1.0, 0.0)
    glLineWidth(2.0)

    glBegin(GL_LINE_STRIP)
    glVertex2f(-0.8, 0.0)
    glVertex2f(-0.4, 0.5)
    glVertex2f(0.0, 0.0)
    glVertex2f(0.4, 0.5)
    glVertex2f(0.8, 0.0)
    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"ZigZag")
glutDisplayFunc(display)
glutMainLoop()