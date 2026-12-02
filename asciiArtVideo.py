import cv2
import os

def extractFrames(videoPath, outputFolder):
    cap = cv2.VideoCapture(videoPath)
    if not cap.isOpened():
        print(f"Error: Can't open video {videoPath}, please try again")
        return

    frameCount = 0
    while True:
        success, frame = cap.read()
        if not success:
            break #if not success  = no more frames
        frameFilename = os.path.join(outputFolder, f"frame_{frameCount:04d}.jpg")
        cv2.imwrite(frameFilename, frame)
        frameCount += 1

    cap.release()
    print(f"Successfully extracted {frameCount} to '{outputFolder}' :3")


extractFrames('video/test.mp4', 'frames')