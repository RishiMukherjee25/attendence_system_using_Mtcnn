import cv2
from mtcnn import MTCNN

print("OpenCV Version:", cv2.__version__)

detector = MTCNN()

print("MTCNN Loaded Successfully")