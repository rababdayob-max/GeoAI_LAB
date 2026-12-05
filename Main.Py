from pathlib import Path
import streamlit as st
import rasterio
from rasterio.io import MemoryFile

# Project paths
BASE_DIR = Path(__file__).resolve().parent
ICON_PATH = BASE_DIR / "favicon.ico.jpg"
DATA_DIR = BASE_DIR / "Data" / "Sentinel_2"

# Page configuration
st.set_page_config(
    page_title="GeoAI Lab",
    page_icon=str(ICON_PATH) if ICON_PATH.exists() else "🌍",
    layout="wide"
)

# Sidebar Navigation
with st.sidebar:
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

# Home Page
if page == "Home":

    header_col1, header_col2 = st.columns([1, 4])

    with header_col1:
        if ICON_PATH.exists():
            st.image(str(ICON_PATH), width=180)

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

    st.write(
        "An integrated platform for satellite imagery "
        "processing, spectral analysis, and AI-based "
        "land cover classification."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Satellite Data", "Sentinel-2")

    with col2:
        st.metric("Spectral Bands", "6 Bands")

    with col3:
        st.metric("AI Model", "Deep Learning")

    st.divider()
    st.subheader("📊 GeoAI Dashboard")

    if DATA_DIR.exists():
        files = sorted(
            list(DATA_DIR.glob("*.tif")) +
            list(DATA_DIR.glob("*.tiff"))
        )

        total_bands = 0

        for file in files:
            with rasterio.open(file) as src:
                total_bands += src.count

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric("Satellite Images", len(files))

        with c2:
            st.metric("Spectral Bands", total_bands)

        with c3:
            st.metric(
                "Data Status",
                "Available" if files else "Empty"
            )

        with c4:
            st.metric("Analysis Mode", "Land Cover")

    else:
        st.warning(
            "Satellite data folder is not available yet."
        )

# Satellite Data Page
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

        st.subheader("Raster Information")

        for uploaded_file in uploaded_files:

            st.write(f"{uploaded_file.name}")

            try:
                with MemoryFile(
                    uploaded_file.getvalue()
                ) as memfile:

                    with memfile.open() as dataset:

                        st.write("CRS:", dataset.crs)
                        st.write("Width:", dataset.width)
                        st.write("Height:", dataset.height)
                        st.write("Bands:", dataset.count)
                        st.write("Data Type:", dataset.dtypes)
                        st.write("Bounds:", dataset.bounds)

            except Exception as e:
                st.error(
                    f"Could not read image: {e}"
                )

    else:
        st.info("No satellite bands uploaded yet.")

    st.divider()
    st.subheader("Stored Satellite Data")

    if DATA_DIR.exists():
