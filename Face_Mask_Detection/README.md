# Face Mask Detection

Finds faces in an image and classifies each one as wearing a mask or not.

## Dataset

A labelled face mask image dataset with a training CSV (`Training_set_face_mask.csv`, 11,264 images labelled
`with_mask` or `without_mask`), a test CSV and the image folders. The notebook reads it from Google Drive; the images
are not included in this repository.

## Approach

1. Detect faces with OpenCV's pre-trained Haar cascade (`haarcascade_frontalface_default.xml`).
2. Crop each detected face, convert it to grayscale and resize it to 50 x 50 pixels, giving 2,500 features.
3. 7,232 training images had a detectable face. Split them 80 / 20 into training and validation sets.
4. Train a logistic regression classifier.
5. Draw the detected face and the predicted label on a test image.

## Results

Validation accuracy: **87.70%**.
