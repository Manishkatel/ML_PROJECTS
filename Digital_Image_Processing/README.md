# Digital Image Processing

Hands-on image processing with OpenCV and NumPy on a few example photos.

## Images

The notebook uploads its own images in Google Colab: a coastal scenery painting, a portrait, a landscape photo of
upstate New York and a photo of coins. They are not included in this repository; any similar images work.

## What the notebook covers

- Reading images, BGR to RGB and grayscale conversion, image size and shape
- The average colour of an image
- A horizontal gradient image computed pixel by pixel
- The negative of an image
- Global thresholding, before and after Gaussian blur, and adaptive Gaussian thresholding
- Removing a colour range with an HSV mask (the blue sky) and replacing it with white
- Preparing a coin image for segmentation: grayscale, blur and inverted binary threshold

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Digital_Image_Processing.ipynb
```

The `files.upload()` cells only work in Google Colab. Locally, replace them with the paths of your own images.

## Folder structure

```
Digital_Image_Processing/
├── README.md
├── requirements.txt
└── notebooks/
    └── Digital_Image_Processing.ipynb
```

Originally developed in [DigitalImageProcessing](https://github.com/Manishkatel/DigitalImageProcessing).
