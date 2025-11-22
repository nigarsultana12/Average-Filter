import cv2 
import numpy as np 
import matplotlib.pyplot as plt 
image_path = 'Image Path' 
img = cv2.imread(image_path) 
if img is None: 
print("Error: Image not found!") 
else: 
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) 
def manual_average_filter(image, kernel_size): 
pad = kernel_size // 2 
padded = np.pad(image,  
((pad, pad), (pad, pad), (0, 0)),  
mode='constant', constant_values=0) 
output = np.zeros_like(image) 
for i in range(image.shape[0]): 
for j in range(image.shape[1]): 
region = padded[i:i+kernel_size, j:j+kernel_size] 
avg_val = np.mean(region, axis=(0,1)) 
output[i, j] = avg_val 
return output.astype(np.uint8) 
kernel_size = 5 
avg_filtered = manual_average_filter(img_rgb, kernel_size) 
plt.figure(figsize=(12,6)) 
plt.subplot(1,2,1) 
plt.imshow(img_rgb) 
plt.title("Original Image") 
plt.axis("off") 
plt.subplot(1,2,2) 
plt.imshow(avg_filtered) 
plt.title(f"Manual Average Filter ({kernel_size}x{kernel_size})") 
plt.axis("off") 
plt.show()
