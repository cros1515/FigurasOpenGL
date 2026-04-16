from OpenGL.GL import *
from OpenGL.GLUT import *

mouse_x = 0
mouse_y = 0

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    x = (mouse_x / 250.0) - 1
    y = -(mouse_y / 250.0) + 1

    glLoadIdentity()
    glTranslatef(x, y, 0)

    glColor3f(1.0, 1.0, 1.0)

    glBegin(GL_TRIANGLES)
    glVertex2f(0.0, 0.2)
    glVertex2f(-0.2, -0.2)
    glVertex2f(0.2, -0.2)
    glEnd()

    glFlush()

def motion(x, y):
    global mouse_x, mouse_y
    mouse_x = x
    mouse_y = y
    glutPostRedisplay()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Mouse")
glutDisplayFunc(display)
glutPassiveMotionFunc(motion)
glutMainLoop()