import streamlit as st
from PIL import Image, ImageOps
from io import BytesIO
import zipfile

st.set_page_config(
    page_title="vampt",
    layout="wide"
)

def dracula_markdown() -> str:
    """
    Returns a markdown-formatted string explaining the Dracula theme.

    The content includes a brief description of the Dracula color scheme,
    its core palette, how it is applied within this application, and a
    reference link for further exploration.

    Returns:
        str: Markdown string to be rendered in the Streamlit interface.
    """
    return """
        **About the Dracula Theme**

        Dracula is a popular color scheme designed for code editors, terminals, and user interfaces. It is known for its carefully balanced contrast, vibrant accents, and dark background, making it both aesthetically pleasing and comfortable for long-term use.

        The theme focuses on readability while maintaining a distinctive visual identity inspired by a dark, modern palette.

        **Core Color Palette**

        The Dracula theme is built around a small set of carefully selected colors:

        - Background: `#282A36`
        - Current Line: `#44475A`
        - Foreground: `#F8F8F2`
        - Comment: `#6272A4`
        - Cyan: `#8BE9FD`
        - Green: `#50FA7B`
        - Orange: `#FFB86C`
        - Pink: `#FF79C6`
        - Purple: `#BD93F9`
        - Red: `#FF5555`
        - Yellow: `#F1FA8C`

        These colors are designed to provide strong contrast while avoiding eye strain, making them ideal for both development environments and visual transformations like the one used in this application.

        **How It Is Used Here**

        In this tool, images are first converted to grayscale and then remapped using a subset of the Dracula palette. This creates a stylized effect that preserves structure while applying the theme’s visual identity.

        **Learn More**

        To explore the Dracula theme in more detail, including how to contribute or use it in other tools, visit:

        https://draculatheme.com/contribute
    """

def apply_dracula(image):
    """
    Applies the Dracula color palette to a given image.

    The image is first converted to grayscale and then colorized using
    predefined Dracula theme colors to produce a stylized output.

    Args:
        image (PIL.Image.Image): Input image to be processed.

    Returns:
        PIL.Image.Image: Colorized image using the Dracula palette.
    """
    dracula_dark = (40, 42, 54)
    dracula_mid = (68, 71, 90)
    dracula_white = (248, 248, 242)
    return ImageOps.colorize(
        image.convert("L"),
        black=dracula_dark,
        white=dracula_white,
        mid=dracula_mid
    )

def process_image(file):
    """
    Processes an uploaded image file and returns it as a PNG in memory.

    The function opens the input file, applies the Dracula transformation,
    and stores the result in a BytesIO buffer for download or display.

    Args:
        file (UploadedFile | file-like object): Image file uploaded via Streamlit.

    Returns:
        BytesIO: In-memory PNG image ready for download or rendering.
    """
    img = Image.open(file)
    processed = apply_dracula(img)

    img_bytes = BytesIO()
    processed.save(img_bytes, format="PNG")
    img_bytes.seek(0)

    return img_bytes

def vampt() -> None:
    """
    Main entry point for the Streamlit application.

    Handles the full user interface and workflow, including:
    - Displaying the application title and informational content
    - Uploading one or multiple image files
    - Processing images using the Dracula filter
    - Providing download options (single PNG or ZIP for multiple images)
    - Displaying references and attribution

    Returns:
        None
    """
    st.title("VAMPT - Dracula Wallpaper Tool")

    with st.expander("Learn about the Dracula theme"):
        st.markdown(dracula_markdown())

    uploaded_files = st.file_uploader(
        "Upload one or more images",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True
    )

    if uploaded_files:
        if st.button("Process images"):
            processed_images = []

            for file in uploaded_files:
                img_bytes = process_image(file)
                processed_images.append((file.name, img_bytes))

            # Case 1: Just one image
            if len(processed_images) == 1:
                filename, img_bytes = processed_images[0]

                st.image(img_bytes, caption="Image processed")

                st.download_button(
                    label="Download PNG",
                    data=img_bytes,
                    file_name=f"vampt_{filename}.png",
                    mime="image/png"
                )

            # Case 2: Multiple images → ZIP
            else:
                zip_buffer = BytesIO()

                with zipfile.ZipFile(zip_buffer, "w") as zip_file:
                    for filename, img_bytes in processed_images:
                        zip_file.writestr(
                            f"vampt_{filename}.png",
                            img_bytes.getvalue()
                        )

                zip_buffer.seek(0)

                st.success(f"{len(processed_images)} images processed!")

                st.download_button(
                    label="Download ZIP",
                    data=zip_buffer,
                    file_name="vampt_images.zip",
                    mime="application/zip"
                )

    st.markdown("---")

    st.markdown("""
    ### References

    This project is inspired by the original VAMPT tool developed by alexanderpareja.

    Original repository:
    https://github.com/alexanderpareja/vampt/tree/main
    """)

if __name__ == "__main__":
    vampt()