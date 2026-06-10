import matplotlib.pyplot as plt
import numpy as np

#function 1
def load_image(image_path):
    img = plt.imread(image_path)
    print(f"Original Image Shape--> {img.shape}")
    return img

#function 2
def display_image(img, title="Image", cmap=None):
    plt.imshow(img, cmap=cmap)
    plt.title(title)
    plt.axis('off')
    plt.show()

#function 3
def crop_image(img, start_row, end_row, start_col, end_col):
    cropped = img[start_row:end_row, start_col:end_col]
    return cropped

#function 4
def flip_image(img, direction='horizontal'):
    if direction == 'horizontal':
        return img[:, ::-1, :]
    elif direction == 'vertical':
        return img[::-1, :, :]
    return img

#function 5
def adjust_bright(img, value):
    img_float = img.astype(np.float32)
    bright_img = img_float + value
    bright_img = np.clip(bright_img, 0, 255)
    return bright_img.astype(np.uint8)

#function 6
def convert_to_grayscale(img):
    R = img[:, :, 0]
    G = img[:, :, 1]
    B = img[:, :, 2]
    gray = 0.299 * R + 0.587 * G + 0.114 * B
    return gray.astype(np.uint8)


#INPUT
original_img = load_image("image.jpeg")
display_image(original_img, "Original Image")


height, width, _ = original_img.shape

start_row = int(height * 0.2)
end_row = int(height *0.8)
start_col = int(width * 0.2)
end_col = int(width * 0.8)     

cropped = crop_image(original_img, start_row, end_row, start_col, end_col)
display_image(cropped, "Cropped Image")

flipped = flip_image(original_img, direction='horizontal')
display_image(flipped, "Flipped Image")

bright = adjust_bright(original_img, 60)
display_image(bright, "Brighter Image")

gray_img = convert_to_grayscale(original_img)
display_image(gray_img, "Grayscale Image", cmap='gray')






  
