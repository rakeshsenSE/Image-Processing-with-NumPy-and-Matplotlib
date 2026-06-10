# Basic Image Processing with NumPy and Matplotlib

A lightweight Python project that demonstrates core image processing operations from scratch using **NumPy** and **Matplotlib**. Instead of relying on heavy computer vision libraries like OpenCV, this project performs image manipulations directly through multi-dimensional matrix operations.

---

## 🚀 Features

- **Image Loading & Inspection:** Loads images and displays their exact pixel dimensions (shapes) in an RGB matrix.
- **Custom Image Cropping:** Extracts specific regions of interest (ROI) using NumPy array slicing techniques.
- **Image Flipping:** Flips the image horizontally or vertically by reversing array indices.
- **Brightness Adjustment:** Enhances or dims image brightness dynamically using matrix addition and threshold clipping (`np.clip`).
- **Grayscale Conversion:** Converts standard RGB images to grayscale using the professional **Luminosity Formula**:
  $$Gray = 0.299 \times R + 0.587 \times G + 0.114 \times B$$

---

## 📊 Visuals & Outputs

> **Note:** Here is how the application transforms the visual data through matrix manipulation:

| Original Image | Flipped Image | Grayscale Image |
| :---: | :---: | :---: |
| ![Original](image.jpeg) | ![Flipped](<img width="406" height="754" alt="Screenshot 2026-06-11 005059" src="https://github.com/user-attachments/assets/a98477fc-2e72-4073-9bef-7f2543c4a6ba" />
) | ![Grayscale](<img width="407" height="753" alt="Screenshot 2026-06-11 005136" src="https://github.com/user-attachments/assets/a959bb46-a9bd-4126-8cce-ec8d593b34d3" />
) |

*(Tip: Place your actual output screenshots or collage in the repository and update the image paths above so recruiters can see your work instantly!)*

---

## 🛠️ Tech Stack & Prerequisites

- **Language:** Python 3.x
- **Libraries:** NumPy, Matplotlib

---

## 💻 How to Run

Follow these simple steps to set up and run the project locally:

### 1. Clone the Repository
```bash
git clone [https://github.com/rakeshsenSE/Image Processing with NumPy and Matplotlib<img width="406" height="754" alt="Screenshot 2026-06-11 005059" src="https://github.com/user-attachments/assets/cd4a1b06-5d50-45bb-b053-6ebc381de821" />
.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name
