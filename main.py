import matplotlib.pyplot as plt
import numpy as np

#image file load, shape , image data return
# function 1

def load_image(image_path):
  img=plt.imread(image_path)
  print(f"Original Image Shape--> {img.shape}")
  return img

# image screen dakano
#function 2
def display_image(img,title="Imange"):
  plt.imshow(img)
  plt.title(title)
  plt.axis('off')
  plt.show()

#
#function 3
def crop_image(img,start_row,end_row,start_col,end_col):
  cropped=img[start_row:end_row,start_col:end_col]
  return cropped


#function 4
def flip_image(img,driection='horizontal'):
  if driection=='horizontal':
    return img[:,::-1,:]
  elif driection=='vertical':
    return img[::-1,:,:]
  return img

#function5
def adjust_bright(img,value):
  img_float=img.astype(np.float32)
  bright_img=img_float + value
  bright_img=np.clip(bright_img,0,255)
  return bright_img.astype(np.uint8)

#function 6
def convert_to_grayscale(img):
  R=img[:,:,0]
  G=img[:,:,1]
  B=img[:,:,2]
  gray= 0.299*R + 0.587*G + 0.114*B
  return gray.astype(np.uint8)



#INPUT

original_img=load_image("image.jpeg")
display_image(original_img,"Original Image")

cropped=crop_image(original_img,100,400,200,600)
display_image(cropped,"Cropped Image")

flipped=flip_image(original_img,driection='horizontal')
display_image(flipped,"Filpped Image")

bright=adjust_bright(original_img,60)
display_image(bright,"Brighter Image")

gray_img=convert_to_grayscale(original_img)
plt.imshow(gray_img,cmap='gray')
plt.title("Grayscale Image")
plt.axis('off')
plt.show()






  