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

    # 🔥 Cambiamos la cámara para ver el cilindro en ángulo
    gluLookAt(4,4,6, 0,0,0, 0,1,0)

    quad = gluNewQuadric()

    # 🔄 Rotamos el cilindro para verlo mejor
    glRotatef(-180, 1, 0, 0)

    # 🟢 Cuerpo
    glColor3f(0,1,0)
    gluCylinder(quad, 1, 1, 2, 30, 30)

    # 🔴 Base inferior
    glPushMatrix()
    glColor3f(1,0,0)
    gluDisk(quad, 0, 1, 30, 1)
    glPopMatrix()

    # 🟡 Tapa superior
    glPushMatrix()
    glTranslatef(0, 0, 2)
    glColor3f(1,1,0)
    gluDisk(quad, 0, 1, 30, 1)
    glPopMatrix()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(500,500)
glutCreateWindow(b"Cilindro 3D Correcto")

init()
glutDisplayFunc(display)
glutMainLoop()