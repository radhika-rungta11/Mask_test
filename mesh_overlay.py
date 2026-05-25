import cv2

def draw_fake_mesh(frame, x, y, w, h):
    rows, cols = 5, 5

    for i in range(rows):
        cv2.line(frame, (x, y + i*h//rows), (x+w, y + i*h//rows), (255,0,255), 1)

    for j in range(cols):
        cv2.line(frame, (x + j*w//cols, y), (x + j*w//cols, y+h), (255,0,255), 1)

    cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,255), 2)
    return frame