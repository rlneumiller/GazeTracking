"""
Demonstration of the GazeTracking library.
Tracks and displays only the position of the pupils as bright green crosses on a black background.
"""

import cv2
from gaze_tracking import GazeTracking

gaze = GazeTracking()

webcam = cv2.VideoCapture(0)
#webcam.set(cv2.CAP_PROP_FRAME_WIDTH, 480)
#webcam.set(cv2.CAP_PROP_FRAME_HEIGHT, 640)

while True:
    # Get a new frame from the webcam
    _, frame = webcam.read()

    # Analyze the frame with GazeTracking
    gaze.refresh(frame)

    # Get pupil coordinates
    left_pupil = gaze.pupil_left_coords()
    right_pupil = gaze.pupil_right_coords()

    # Create a black background
    black_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    black_frame[:] = 0
    black_frame = cv2.cvtColor(black_frame, cv2.COLOR_GRAY2BGR)

    # Draw bright green crosses at pupil positions, flipping horizontally
    cross_color = (0, 255, 0)  # Bright green in BGR
    cross_thickness = 2
    cross_size = 10

    frame_width = black_frame.shape[1]
    frame_height = black_frame.shape[0]

    # Display camera resolution in the upper left
    cv2.putText(
        black_frame,
        f"Resolution: {frame_width}x{frame_height}",
        (10, 20),
        cv2.FONT_HERSHEY_DUPLEX,
        0.7,
        (200, 200, 200),
        1
    )

    for pupil in [left_pupil, right_pupil]:
        if pupil is not None:
            x, y = pupil
            x = frame_width - int(x)
            cv2.drawMarker(
                black_frame, (x, int(y)), cross_color,
                markerType=cv2.MARKER_CROSS, markerSize=cross_size, thickness=cross_thickness
            )

    # Display coordinates in the upper left as plain numbers
    if left_pupil is not None:
        lx, ly = map(int, left_pupil)
        cv2.putText(black_frame, f"L: ({lx}, {ly})", (10, 40), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)
    else:
        cv2.putText(black_frame, "L: ", (10, 40), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)

    if right_pupil is not None:
        rx, ry = map(int, right_pupil)
        cv2.putText(black_frame, f"R: ({rx}, {ry})", (10, 70), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)
    else:
        cv2.putText(black_frame, "R: ", (10, 70), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)

    cv2.imshow("", black_frame)

    if cv2.waitKey(1) == 27:
        break

webcam.release()
cv2.destroyAllWindows()
