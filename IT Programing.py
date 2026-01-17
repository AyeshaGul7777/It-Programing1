import cv2
import os
from pathlib import Path
from IPython.display import Image

# Load the video
video_path = "/mnt/data/Recording 2025-05-11 224013.mp4"
output_image_path = "/mnt/data/first_frame.jpg"

# Open video file
cap = cv2.VideoCapture(video_path)

# Read the first frame
success, frame = cap.read()
if success:
    # Save the first frame as an image
    cv2.imwrite(output_image_path, frame)

# Release the video capture object
cap.release()

# Show the path to the saved image for user review
output_image_path




import cv2
import os
from pathlib import Path
from IPython.display import Image

# Load the video
video_path = "/mnt/data/Recording 2025-05-11 224013.mp4"
output_image_path = "/mnt/data/first_frame.jpg"

# Open video file
cap = cv2.VideoCapture(video_path)

# Read the first frame
success, frame = cap.read()
if success:
    # Save the first frame as an image
    cv2.imwrite(output_image_path, frame)

# Release the video capture object
cap.release()

# Show the path to the saved image for user review
output_image_path








import cv2
import os
from pathlib import Path
from IPython.display import Image

# Load the video
video_path = "/mnt/data/Recording 2025-05-11 224013.mp4"
output_image_path = "/mnt/data/first_frame.jpg"

# Open video file
cap = cv2.VideoCapture(video_path)

# Read the first frame
success, frame = cap.read()
if success:
    # Save the first frame as an image
    cv2.imwrite(output_image_path, frame)

# Release the video capture object
cap.release()

# Show the path to the saved image for user review
output_image_path
