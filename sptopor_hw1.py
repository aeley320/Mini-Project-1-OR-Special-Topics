# Install packages
#!pip install pydicom SimpleITK matplotlib
import pydicom
import SimpleITK as sitk
import matplotlib.pyplot as plt
import numpy as np
import os

# Example: load a single case (user downloads DICOM series from TCIA)
dicom_dir_1 = r"C:\Users\jenny\Desktop\LIDC-IDRI\LIDC-IDRI\LIDC-IDRI-0001\01-01-2000-30178\3000566.000000-03192"
dicom_dir_2 = r"C:\Users\jenny\Desktop\LIDC-IDRI\LIDC-IDRI\LIDC-IDRI-0040\01-01-2000-70857\3000578.000000-33640"
dicom_dir_3 = r"C:\Users\jenny\Desktop\LIDC-IDRI\LIDC-IDRI\LIDC-IDRI-0039\01-01-2000-49300\3000517.000000-01463"
dicom_dir_4 = r"C:\Users\jenny\Desktop\LIDC-IDRI\LIDC-IDRI\LIDC-IDRI-0041\01-01-2000-19169\3000568.000000-87015"
dicom_dir_5 = r"C:\Users\jenny\Desktop\LIDC-IDRI\LIDC-IDRI\LIDC-IDRI-0042\01-01-2000-33377\3000579.000000-20341"

def evaluate_dicom(dicom_dir, case_id):
    # Read series
    reader = sitk.ImageSeriesReader()
    series_ids = reader.GetGDCMSeriesIDs(dicom_dir)
    series_file_names = reader.GetGDCMSeriesFileNames(dicom_dir, series_ids[0])
    reader.SetFileNames(series_file_names)
    image = reader.Execute()

    # Define file name
    file_name = f"output_case{case_id}.nii.gz"

    # Convert to NIfTI
    sitk.WriteImage(image, file_name)

    # Extract metadata from one slice
    ds = pydicom.dcmread(series_file_names[0])
    print("Pixel Spacing:", ds.PixelSpacing)
    print("Slice Thickness:", ds.SliceThickness)
    print("Reconstruction Kernel:", ds.get("ConvolutionKernel", "N/A"))

    # Visualize middle slice
    array = sitk.GetArrayFromImage(image)
    mid_slice = array[array.shape[0]//2]
    plt.imshow(mid_slice, cmap="gray")
    plt.title("CT Slice")
    plt.colorbar(label="HU")
    plt.show()

    # HU histogram
    plt.hist(mid_slice.flatten(), bins=100, color="blue")
    plt.title("HU Histogram")
    plt.xlabel("Hounsfield Units")
    plt.ylabel("Frequency")
    plt.show()

# Evaluate multiple cases
evaluate_dicom(dicom_dir_1, '0001')
evaluate_dicom(dicom_dir_2, '0040')
evaluate_dicom(dicom_dir_3, '0039')
evaluate_dicom(dicom_dir_4, '0041')
evaluate_dicom(dicom_dir_5, '0042')