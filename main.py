import cv2
from mask_utils import generate_sample_mask, get_contour
from mesh_overlay import draw_fake_mesh

cap = cv2.VideoCapture("video.mp4")
  
tracker = cv2.TrackerCSRT_create()
initialized = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # STEP 1: Generate mask
    mask = generate_sample_mask(frame)

    # STEP 2: Extract contour
    contour = get_contour(mask)

    if contour is not None:
        x, y, w, h = cv2.boundingRect(contour)

        # STEP 3: Initialize tracker
        if not initialized:
            tracker.init(frame, (x, y, w, h))
            initialized = True
        else:
            success, box = tracker.update(frame)
            if success:
                x, y, w, h = map(int, box)

        # STEP 4: Draw silhouette
        cv2.drawContours(frame, [contour], -1, (0, 0, 255), 3)

        # STEP 5: Draw tracking box
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        # STEP 6: Draw mesh overlay
        frame = draw_fake_mesh(frame, x, y, w, h)

    # STEP 7: Mask overlay
    overlay = frame.copy()
    overlay[mask > 0] = (255, 0, 0)
    frame = cv2.addWeighted(frame, 1, overlay, 0.4, 0)

    cv2.imshow("Silhouette Tracking", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
