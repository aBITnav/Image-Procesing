# Image Processing Algorithms in Python

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A collection of classical Digital Image and Video Processing (IVP) algorithms implemented in Python — primarily from scratch alongside OpenCV, NumPy, SciPy, Matplotlib, and scikit-image demonstrations.

## Repository Structure

```text
.
├── pixel_geometry/                         # Mirroring, 4/8/m-paths, connectivity & component counting
├── intensity_and_spatial_filtering/        # Contrast stretching, histogram equalization, box/order filters
├── connected_components_and_sharpening/    # Largest component bounding box & unsharp masking
├── frequency_domain_and_denoising/         # Alpha-trimmed mean, 2D FFT spectrum & ideal low-pass DFT
├── morphological_operations/               # Erosion, dilation, opening, closing & multi-stage pipeline
├── image_segmentation/                     # Local adaptive & Sauvola thresholding, region growing, quadtree
├── edge_detection/                         # Sobel, Prewitt, and Laplacian of Gaussian (LoG) operators
├── hough_transform_and_coding/             # Probabilistic Hough lines, run-length encoding & Shannon-Fano
├── compression_and_shape_descriptors/      # Block truncation coding (BTC), Freeman chain code & Euler number
├── docs/                                   # Course reference PDFs and assignment handouts
├── requirements.txt
└── LICENSE
```

## Setup

Create a virtual environment and install the required packages:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running Any Script

Every script resolves its bundled sample image relative to its own file path, so you can run scripts from the repository root (or any working directory):

```bash
python3 <folder>/<script_name>.py
```

All image-based scripts also accept an optional custom image path as the first CLI argument:

```bash
python3 edge_detection/sobel_and_prewitt_edges.py /path/to/your/image.png
```

> **Note:** Most scripts display intermediate and output images via OpenCV (`cv2.imshow`) or Matplotlib (`plt.show`). Press any key on an OpenCV window to advance to the next stage.

---

## Implemented Algorithms

### 1. Pixel Geometry & Connectivity (`pixel_geometry/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`mirror_image.py`](pixel_geometry/mirror_image.py) | Horizontal reflection (mirror image) of a grayscale image | `pixel_geometry/samples/sample1.png` |
| [`path_finding_4_connected.py`](pixel_geometry/path_finding_4_connected.py) | 4-connected DFS path search between user-supplied source and destination coordinates | `pixel_geometry/samples/sample2.png` |
| [`path_finding_8_connected.py`](pixel_geometry/path_finding_8_connected.py) | 8-connected DFS path search between source and destination coordinates | `pixel_geometry/samples/sample2.png` |
| [`path_finding_m_connected.py`](pixel_geometry/path_finding_m_connected.py) | m-connected DFS path search between source and destination coordinates | `pixel_geometry/samples/sample2.png` |
| [`check_8_connectivity.py`](pixel_geometry/check_8_connectivity.py) | Verifies whether an 8-connected foreground path exists between two pixels | `pixel_geometry/samples/sample2.png` |
| [`convert_8_path_to_4_path.py`](pixel_geometry/convert_8_path_to_4_path.py) | Converts a 1-pixel-thick 8-connected foreground path into a 4-connected path | `pixel_geometry/samples/sample1.png` |
| [`connected_components_count.py`](pixel_geometry/connected_components_count.py) | Counts the total number of 8-connected foreground components in a binary image | `pixel_geometry/samples/sample2.png` |

Example:

```bash
python3 pixel_geometry/connected_components_count.py
```

---

### 2. Intensity Transforms & Spatial Filtering (`intensity_and_spatial_filtering/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`contrast_stretching.py`](intensity_and_spatial_filtering/contrast_stretching.py) | Min-max linear intensity normalization stretching `[min, max]` to `[0, 255]` | `intensity_and_spatial_filtering/samples/sample1.png` |
| [`histogram_plot.py`](intensity_and_spatial_filtering/histogram_plot.py) | Computes and plots grayscale intensity histograms via `cv2.calcHist` | `intensity_and_spatial_filtering/samples/sample2.png` |
| [`histogram_equalization.py`](intensity_and_spatial_filtering/histogram_equalization.py) | From-scratch CDF-based histogram equalization with before/after histogram plots | `intensity_and_spatial_filtering/samples/sample2.png` |
| [`sub_histogram_equalization.py`](intensity_and_spatial_filtering/sub_histogram_equalization.py) | Gaussian histogram smoothing, OpenCV global equalization, and multi-partition sub-histogram equalization | `intensity_and_spatial_filtering/samples/sample2.png` |
| [`mean_box_filter.py`](intensity_and_spatial_filtering/mean_box_filter.py) | From-scratch spatial mean (box) smoothing across `3x3`, `5x5`, `7x7`, and `9x9` kernels | `intensity_and_spatial_filtering/samples/sample3.png` |
| [`order_statistic_and_weighted_filters.py`](intensity_and_spatial_filtering/order_statistic_and_weighted_filters.py) | From-scratch `3x3` min, max, median, and custom weighted spatial filters | `intensity_and_spatial_filtering/samples/sample3.png` |
| [`opencv_spatial_filters.py`](intensity_and_spatial_filtering/opencv_spatial_filters.py) | OpenCV box blur (`3x3`–`11x11`), median blur (`3x3`, `5x5`), and custom `5x5` min/max filters | `intensity_and_spatial_filtering/samples/sample3.png` |

Example:

```bash
python3 intensity_and_spatial_filtering/histogram_equalization.py
```

---

### 3. Connected Components & Sharpening (`connected_components_and_sharpening/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`largest_component_bounding_box.py`](connected_components_and_sharpening/largest_component_bounding_box.py) | Binary thresholding, largest 8-connected component bounding box detection, and `3x3` median filtering | `connected_components_and_sharpening/samples/sample1.png` |
| [`unsharp_masking.py`](connected_components_and_sharpening/unsharp_masking.py) | Unsharp masking (`k = 0.75` and `k = 1.0`) using a `5x5` mean-filter blur mask | `connected_components_and_sharpening/samples/sample2.png` |

Example:

```bash
python3 connected_components_and_sharpening/unsharp_masking.py
```

---

### 4. Frequency Domain & Denoising (`frequency_domain_and_denoising/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`alpha_trimmed_mean_filter.py`](frequency_domain_and_denoising/alpha_trimmed_mean_filter.py) | Alpha-trimmed mean denoising (dropping local min/max) with `3x3` and `5x5` windows | `frequency_domain_and_denoising/samples/sample1.png` |
| [`dft_lowpass_filter.py`](frequency_domain_and_denoising/dft_lowpass_filter.py) | `3x3` mean smoothing, log magnitude FFT spectrum, and ideal low-pass frequency filtering via `cv2.dft` / `cv2.idft` | `frequency_domain_and_denoising/samples/sample2.jpg` |
| [`fft_spectrum_and_inverse.py`](frequency_domain_and_denoising/fft_spectrum_and_inverse.py) | Side-by-side visualization of 2D FFT spectrum, centered spectrum, and inverse FFT reconstruction | `frequency_domain_and_denoising/samples/nature.jpg` |

Example:

```bash
python3 frequency_domain_and_denoising/fft_spectrum_and_inverse.py
```

---

### 5. Morphological Operations (`morphological_operations/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`opening_and_closing.py`](morphological_operations/opening_and_closing.py) | From-scratch `3x3` binary erosion, dilation, morphological opening, and closing | `morphological_operations/samples/sample1.bmp` |
| [`denoise_edge_morphology_pipeline.py`](morphological_operations/denoise_edge_morphology_pipeline.py) | Multi-stage pipeline: `3x3` median denoising → Sobel edges → dilation → closing → diagonal ROI masking → erosion | `morphological_operations/samples/sample2.png` (also includes `sample_pipeline.png`) |

Example:

```bash
python3 morphological_operations/opening_and_closing.py
```

---

### 6. Image Segmentation (`image_segmentation/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`local_adaptive_thresholding.py`](image_segmentation/local_adaptive_thresholding.py) | Local mean & standard-deviation adaptive thresholding (`T = μ - 0.2σ - 10`, `25x25` window) | `image_segmentation/samples/sample1l.png` (full-res variant: `sample1.png`) |
| [`sauvola_thresholding.py`](image_segmentation/sauvola_thresholding.py) | Sauvola local adaptive thresholding (`T = m · (1 + k · (σ/R - 1))`) | `image_segmentation/samples/sample1.png` |
| [`region_growing.py`](image_segmentation/region_growing.py) | 8-connected seeded region growing via DFS using neighborhood mean intensity similarity | `image_segmentation/samples/sample2.png` |
| [`quadtree_split_segmentation.py`](image_segmentation/quadtree_split_segmentation.py) | Recursive quadtree region-splitting segmentation based on local intensity range homogeneity | `image_segmentation/samples/sample3.png` |

Example:

```bash
python3 image_segmentation/quadtree_split_segmentation.py
```

---

### 7. Edge Detection (`edge_detection/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`sobel_and_prewitt_edges.py`](edge_detection/sobel_and_prewitt_edges.py) | From-scratch horizontal/vertical Sobel and Prewitt gradient magnitude and binary edge detection | `edge_detection/samples/sample1.jpeg` |
| [`laplacian_of_gaussian_edges.py`](edge_detection/laplacian_of_gaussian_edges.py) | Trimmed-mean denoising followed by a `5x5` Laplacian of Gaussian (LoG) kernel | `edge_detection/samples/sample2.png` |
| [`smoothed_sobel_edges.py`](edge_detection/smoothed_sobel_edges.py) | Trimmed-mean smoothing followed by `3x3` Sobel gradient edge detection | `edge_detection/samples/sample3.png` |

Example:

```bash
python3 edge_detection/sobel_and_prewitt_edges.py
```

---

### 8. Hough Transform & Lossless Coding (`hough_transform_and_coding/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`hough_line_detection.py`](hough_transform_and_coding/hough_line_detection.py) | Canny edge detection + Probabilistic Hough Line Transform (`cv2.HoughLinesP`) with line overlay | `edge_detection/samples/sample1.jpeg` |
| [`run_length_encoding.py`](hough_transform_and_coding/run_length_encoding.py) | Column-wise Run-Length Encoding (RLE) on an `8x8` grayscale intensity matrix | *(self-contained matrix)* |
| [`shannon_fano_coding.py`](hough_transform_and_coding/shannon_fano_coding.py) | Recursive Shannon-Fano prefix coding over sampled image histogram intensities | `intensity_and_spatial_filtering/samples/sample2.png` |

Example:

```bash
python3 hough_transform_and_coding/run_length_encoding.py
```

---

### 9. Compression & Shape Descriptors (`compression_and_shape_descriptors/`)

| Script | Algorithm / Task | Default Sample Image |
| --- | --- | --- |
| [`block_truncation_coding.py`](compression_and_shape_descriptors/block_truncation_coding.py) | `4x4` Block Truncation Coding (BTC) lossy grayscale image compression | `compression_and_shape_descriptors/samples/sample1.jpg` |
| [`freeman_chain_code.py`](compression_and_shape_descriptors/freeman_chain_code.py) | Binary thresholding + 8-directional Freeman chain code contour tracing | `compression_and_shape_descriptors/samples/sample2.jpg` |
| [`otsu_euler_number.py`](compression_and_shape_descriptors/otsu_euler_number.py) | Otsu automatic thresholding and topological Euler number computation (`skimage.measure.euler_number`) | `compression_and_shape_descriptors/samples/sample3.png` |

Example:

```bash
python3 compression_and_shape_descriptors/block_truncation_coding.py
```

---

## Reference Materials (`docs/`)

Course handouts and lecture slides preserved in [`docs/`](docs/):
- `IVP-Assignment-1.pdf`, `IVP-Assignment-3.pdf`, `IVP-Assignment-7.pdf`
- `IVPLab-Quiz1.pdf`, `Image-Segmentation-II.pdf`, `Pixel-Geometry.pdf`, `Instructions_Assignment_Submission.pdf`

## License

This project is licensed under the [MIT License](LICENSE).
