## VAMPT - Dracula Image Converter (Streamlit)

![screenshot](https://user-images.githubusercontent.com/134826922/266882902-9bb83ae7-5e41-4c96-b4a8-aac6459d0559.png)

![Python Version](https://img.shields.io/badge/Python-3.7%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Enabled-red)
![Pillow Version](https://img.shields.io/badge/Pillow-8.3.2-blue)

VAMPT is a web-based tool built with Streamlit that converts images into a stylized Dracula-themed color palette. It transforms images into grayscale and applies a dark aesthetic inspired by the Dracula color scheme, producing visually striking results suitable for wallpapers, UI assets, or creative projects.

## Features

- Upload one or multiple images directly through the browser
- Converts images to grayscale and applies a Dracula-themed color filter
- Returns processed images instantly
- Single image download as PNG
- Multiple images bundled automatically into a ZIP file
- Supports common formats such as PNG, JPG, and JPEG

## Installation

Clone this repository to your local machine:

```bash
git clone https://github.com/alexanderpareja/vampt.git
cd vampt
```

Ensure you have Python 3.7 or higher installed.

Install the required dependencies:

```bash
pip install streamlit pillow
```

## Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

After running the command, open the local URL provided in your terminal (typically http://localhost:8501).

## How It Works

1. Upload one or more images using the file uploader
2. Click the "Process images" button
3. The application applies the Dracula color transformation
4. Download:
   - A single PNG file if one image is uploaded
   - A ZIP file containing all processed images if multiple files are uploaded

## Example Output

![screenshot](https://user-images.githubusercontent.com/134826922/266882913-10d57e29-96c3-42a3-bcea-ea346ae99831.png)
![screenshot](https://user-images.githubusercontent.com/134826922/266882919-c02f80b9-ccea-4900-99d2-83c504bfc9f1.png)

## Tech Stack

- Python
- Streamlit
- Pillow

## Notes

This version replaces the [original](https://github.com/alexanderpareja/vampt/tree/main) by `@alexanderpareja` command-line interface with an interactive web interface, making the tool more accessible and user-friendly without requiring terminal usage.
