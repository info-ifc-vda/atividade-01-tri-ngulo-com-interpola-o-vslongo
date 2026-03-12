import glfw
from OpenGL.GL import *


def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glPointSize(3.0)


def fazissoai(x, y, ax, ay, bx, by, cx, cy):
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    if den == 0.0:
        return -1.0, -1.0, -1.0
    l1 = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den
    l2 = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den
    l3 = 1.0 - l1 - l2
    return l1, l2, l3


def render():
    glClear(GL_COLOR_BUFFER_BIT)

    ax, ay = -0.6, -0.6
    bx, by = 0.6, -0.6
    cx, cy = 0.0, 0.6

    ar, ag, ab = 1.0, 0.0, 0.0
    br, bg, bb = 0.0, 1.0, 0.0
    cr, cg, cb = 0.0, 0.0, 1.0

    min_x, max_x = -0.6, 0.6
    min_y, max_y = -0.6, 0.6
    step = 0.02

    glBegin(GL_POINTS)
    y = min_y
    while y <= max_y:
        x = min_x
        while x <= max_x:
            l1, l2, l3 = fazissoai(x, y, ax, ay, bx, by, cx, cy)
            if l1 >= 0.0 and l2 >= 0.0 and l3 >= 0.0:
                r = l1 * ar + l2 * br + l3 * cr
                g = l1 * ag + l2 * bg + l3 * cg
                b = l1 * ab + l2 * bb + l3 * cb
                glColor3f(r, g, b)
                glVertex2f(x, y)
            x += step
        y += step
    glEnd()


def main():
    if not glfw.init():
        return

    window = glfw.create_window(800, 600, "Triângulo com pontos interpolados", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)
    init()

    while not glfw.window_should_close(window):
        glfw.poll_events()
        render()
        glfw.swap_buffers(window)

    glfw.terminate()


if __name__ == "__main__":
    main()

