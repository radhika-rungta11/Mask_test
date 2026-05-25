import imageio
import numpy as np
import matplotlib.pyplot as plt
from skimage.color import rgb2gray
from skimage.filters import threshold_otsu
from skimage.measure import label, regionprops
import matplotlib.animation as animation

# read your video
video = imageio.get_reader("video.mp4")

background = None
frames = []
model_masks = []

for frame in video:

    gray = rgb2gray(frame)

    # first frame becomes background
    if background is None:
        background = gray
        continue

    # motion detection
    diff = np.abs(gray - background)

    thresh = threshold_otsu(diff)
    mask = diff > thresh

    # find connected components
    labels = label(mask)
    regions = regionprops(labels)

    if len(regions) == 0:
        continue

    # choose largest object (your biscuit packet)
    obj = max(regions, key=lambda r: r.area)

    cy, cx = obj.centroid
    cy = int(cy)
    cx = int(cx)

    # create fake 3D model mask
    model = np.zeros_like(mask)
    model[cy-20:cy+20, cx-20:cx+20] = 1

    frames.append(mask)
    model_masks.append(model)

fig, ax = plt.subplots()

def update(i):

    ax.clear()

    real = frames[i]
    model = model_masks[i]

    overlay = np.zeros((real.shape[0], real.shape[1], 3))

    # red = detected object mask
    overlay[:,:,0] = real

    # green = model mask
    overlay[:,:,1] = model

    ax.imshow(overlay)
    ax.set_title("Red = Object Mask | Green = Tracked Model")

ani = animation.FuncAnimation(fig, update, frames=len(frames), interval=40)


plt.show()