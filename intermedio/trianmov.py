from OpenGL.GL import *
from OpenGL.GLUT import *

x_pos = -1.0

def display():
    global x_pos
    glClear(GL_COLOR_BUFFER_BIT)

    glLoadIdentity()
    glTranslatef(x_pos, 0.0, 0.0)

    glColor3f(1.0, 0.0, 0.0)

    glBegin(GL_TRIANGLES)
    glVertex2f(0.0, 0.3)
    glVertex2f(-0.3, -0.3)
    glVertex2f(0.3, -0.3)
    glEnd()

    glFlush()

def update(value):
    global x_pos
    x_pos += 0.01

    if x_pos > 1.0:
        x_pos = -1.0

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Triangulo Movimiento")
glutDisplayFunc(display)
glutTimerFunc(0, update, 0)
glutMainLoop()