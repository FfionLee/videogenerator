import cv2
import os
from PIL import Image
# pillow - image processing library
path="C:/Users/ffion/OneDrive/python open cv/images/slideshow"
os.chdir(path)
print(os.listdir("."))
images=os.listdir(".")
m_w=0
m_h=0
for i in images:
    img=Image.open(os.path.join(path+"/"+i))
    w,h=img.size
    m_w+=w
    m_h+=h
m_w=m_w//len(images)
m_h=m_h//len(images)
for i in images:
    img=Image.open(os.path.join(path+"/"+i))
    imgR=img.resize((m_w,m_h))
    imgR.save(i,"JPEG",quality=95)

video_name="firstvideo.avi"
frame=cv2.imread(os.path.join(path+"/"+images[0]))
video=cv2.VideoWriter(video_name,0,0.1,(m_w,m_h))
for i in images:
    video.write(cv2.imread(os.path.join(path+"/"+i)))
cv2.destroyAllWindows()
video.release()