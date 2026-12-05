from pathlib import Path
import streamlit as st
import rasterio
from rasterio.io import MemoryFile

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "Data" / "Sentinel_2"

# Page configuration
st.set_page_config(
    page_title="GeoAI Lab",
    page_icon=BASE_DIR / "Src" / "favicon.ico.jpg",
    layout="wide"
)
# Sidebar Navigation
with st.sidebar:
    ICON_PATH = BASE_DIR / "favicon.ico.jpg"

if ICON_PATH.exists():
    st.image(str(ICON_PATH), width=120)
    st.title("GeoAI Lab")
    st.caption("Geospatial AI Platform")
    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Home",
            "Satellite Data",
            "Spectral Bands",
            "AI Classification",
            "Results & Maps",
            "Settings"
        ]
    )
    # Main Content

if page == "Home":
    st.title("GeoAI Lab")
    st.subheader("Geospatial Artificial Intelligence Platform")

    st.write(
        "An integrated platform for satellite imagery "
        "processing, spectral analysis, and AI-based "
        "land cover classification."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Satellite Data", "Sentinel-2")

    with col2:
        st.metric("Spectral Bands", "6 Bands")

    with col3:
        st.metric("AI Model", "Deep Learning")

elif page == "Satellite Data":
    st.title("Satellite Data")
    st.subheader("Sentinel-2 Imagery")

    st.write(
        "Upload satellite images for geospatial "
        "analysis and AI processing."
    )

    st.divider()

    uploaded_files = st.file_uploader(
        "Upload Sentinel-2 Bands",
        type=["tif", "tiff"],
        accept_multiple_files=True
    )
    if uploaded_files:
        st.success(
            f"{len(uploaded_files)} bands uploaded successfully!"
        )

        st.write("Uploaded Files:")

        for file in uploaded_files:
            st.write(f"• {file.name}")
            st.subheader("Raster Information")

        for file in uploaded_files:
            with MemoryFile(file.getvalue()) as memfile:
                with memfile.open() as dataset:

                    st.write(f"### {file.name}")

                    st.write("CRS:", dataset.crs)
                    st.write("Width:", dataset.width)
                    st.write("Height:", dataset.height)
                    st.write("Bands:", dataset.count)
                    st.write("Data Type:", dataset.dtypes)
                    st.write("Bounds:", dataset.bounds)        

    else:
        st.info("No satellite bands uploaded yet.")

elif page == "Spectral Bands":
    st.title("Spectral Bands")

elif page == "AI Classification":
    st.title("AI Classification")

elif page == "Results & Maps":
    st.title("Results & Maps")

elif page == "Settings":
    st.title("Settings")
# Main interface - Header

header_col1, header_col2 = st.columns([1, 4])

with header_col1:

    st.image(
        str(BASE_DIR / "Src" / "favicon.ico.jpg"),
        width=180
    )

with header_col2:

    st.title("GeoAI Lab")

    st.subheader(
        "Intelligent Geospatial Analysis & Deep Learning"
    )

    st.markdown(
        "An intelligent platform for satellite image analysis "
        "and deep learning-based land cover classification."
    )

st.divider()

st.header("📡 Satellite Data")

# Check data folder
if not DATA_DIR.exists():

    st.error(f"Data folder not found: {DATA_DIR}")

else:

    files = sorted(
        list(DATA_DIR.glob("*.tif")) +
        list(DATA_DIR.glob("*.tiff"))
    )

    if not files:

        st.warning("No TIFF files found.")

    else:

        st.success(
            f"{len(files)} satellite images detected."
        )
        # Dashboard Statistics

        total_bands = 0

        for file in files:
            with rasterio.open(file) as src:
                total_bands += src.count

        st.divider()

        st.subheader("📊 GeoAI Dashboard")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            with st.container(border=True):
                st.metric("Satellite Images", len(files))

        with col2:
            with st.container(border=True):
                st.metric("Spectral Bands", total_bands)

        with col3:
            with st.container(border=True):
                st.metric("Data Status", "Available")

        with col4:
            with st.container(border=True):
                st.metric("Analysis Mode", "Land Cover")

        st.divider()

        for file in files:

            with st.expander(file.name):

                try:

                    with rasterio.open(file) as src:

                        st.write("Width:", src.width)
                        st.write("Height:", src.height)
                        st.write("Bands:", src.count)
                        st.write("CRS:", str(src.crs))
                        st.write("Resolution:", src.res)

                except Exception as e:

                    st.error(f"Could not read image: {e}")

st.divider()

st.caption("GeoAI Lab | Research Prototype")
