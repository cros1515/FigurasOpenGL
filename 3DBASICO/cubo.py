from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

def init():
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, 1, 1, 50)

    glMatrixMode(GL_MODELVIEW)

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    gluLookAt(4,4,6, 0,0,0, 0,1,0)

    glRotatef(-30, 1, 1, 0)

    glBegin(GL_QUADS)

    glColor3f(1,0,0)
    glVertex3f(-1,1,1); glVertex3f(-1,-1,1); glVertex3f(1,-1,1); glVertex3f(1,1,1)

    glColor3f(0,1,0)
    glVertex3f(-1,1,-1); glVertex3f(-1,-1,-1); glVertex3f(1,-1,-1); glVertex3f(1,1,-1)

    glColor3f(0,0,1)
    glVertex3f(-1,1,1); glVertex3f(-1,-1,1); glVertex3f(-1,-1,-1); glVertex3f(-1,1,-1)

    glColor3f(1,1,0)
    glVertex3f(1,1,1); glVertex3f(1,-1,1); glVertex3f(1,-1,-1); glVertex3f(1,1,-1)

    glColor3f(1,0,1)
    glVertex3f(-1,1,1); glVertex3f(1,1,1); glVertex3f(1,1,-1); glVertex3f(-1,1,-1)

    glColor3f(0,1,1)
    glVertex3f(-1,-1,1); glVertex3f(1,-1,1); glVertex3f(1,-1,-1); glVertex3f(-1,-1,-1)

    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(500,500)
glutCreateWindow(b"Cubo 3D")

init()
glutDisplayFunc(display)
glutMainLoop()