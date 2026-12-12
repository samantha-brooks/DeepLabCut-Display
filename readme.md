# DeepLabCut-Display
A GUI for displaying and analyzing landmark data from DeepLabCut pose estimation models.

This tool complements the output of a DeepLabCut inference by displaying a labeled video alongside coordinate plots of each landmark, with synchronized scrubbing. It also includes a gait parameter calculator for computing frame-by-frame distances, joint angles, and speed from any combination of keypoints.

DeepLabCut is a package for markerless pose estimation of animals using deep learning models. The Github repository for this package can be found here: https://github.com/DeepLabCut/DeepLabCut

This tool was originally developed for the University of Florida Department of Animal Sciences to display locomotion data from livestock ranging from beef heifers to sport horses.

![display example](https://user-images.githubusercontent.com/94328784/184924777-e04cf534-029f-4e1f-8d42-3d661727edef.JPG)

## Download Latest Release

Look on the right side of this page to the 'Releases' panel. Click on the latest version and download `DeepLabCut-Display.exe`. Note that this version is built for 64-bit Windows.

## Build Code From Source

Begin by downloading the codebase from this GitHub page either from the "download zip" option off the green "Code" button or by running this command:

    git clone https://github.com/samantha-brooks/DeepLabCut-Display.git

After cloning the repository or downloading and extracting the zip folder, the required Python libraries need to be installed. ***It is recommended to use a Python virtual environment to manage the libraries.*** A reference for creating virtual environments can be found here: https://docs.python.org/3/tutorial/venv.html

- ***From the root directory of the repository*** create the environment:

    ```python -m venv virt```

- Activate the environment:
  - For Windows command line interface:

    ```virt\Scripts\activate.bat```

  - For Unix/Mac command line interface:

    ```source virt/bin/activate```

- Install the external libraries:

        pip install -r requirements.txt

The application can then be run directly with:

        python mainGUI.py

OR compiled into a standalone executable using PyInstaller (already included in requirements.txt):

        pyinstaller --onefile --windowed --icon=horse.ico mainGUI.py

This creates a `dist` folder containing `DeepLabCut-Display.exe`, which can be shared and run without a Python installation.

## Video Guides
Installation Tutorial: https://youtu.be/Ynq2oSQp2v0
Usage Tutorial: https://youtu.be/U5V9ag9aJ04
