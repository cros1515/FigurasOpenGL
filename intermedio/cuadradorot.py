from OpenGL.GL import *
from OpenGL.GLUT import *

angle = 0

def display():
    global angle
    glClear(GL_COLOR_BUFFER_BIT)

    glLoadIdentity()
    glRotatef(angle, 0, 0, 1)

    glColor3f(0.0, 1.0, 0.0)

    glBegin(GL_QUADS)
    glVertex2f(-0.4, 0.4)
    glVertex2f(-0.4, -0.4)
    glVertex2f(0.4, -0.4)
    glVertex2f(0.4, 0.4)
    glEnd()

    glFlush()

def update(value):
    global angle
    angle += 1

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Rotacion")
glutDisplayFunc(display)
glutTimerFunc(0, update, 0)
glutMainLoop()