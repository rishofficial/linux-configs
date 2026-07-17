# pptx2pdf

A Python utility tool to automatically convert all PowerPoint presentations (`.pptx`) to PDF (`.pdf`) files using LibreOffice's headless command-line interface.

## Files

- [pptx2pdf.py](pptx2pdf.py): The main Python script that runs the conversion.

## Setup Instructions

Follow these steps to set up `pptx2pdf` as a universal system command on Debian/Ubuntu:

### Step 1: Install LibreOffice (If not already installed)

Make sure LibreOffice is installed on your system:
```bash
sudo apt update
sudo apt install libreoffice
```

### Step 2: Create a Local Bin Directory

Create a dedicated directory in your home folder for custom scripts:
```bash
mkdir -p ~/.local/bin
```

### Step 3: Copy the Script and Make it Executable

Copy [pptx2pdf.py](pptx2pdf.py) into your local bin directory:
```bash
cp pptx2pdf.py ~/.local/bin/pptx2pdf
chmod +x ~/.local/bin/pptx2pdf
```

### Step 4: Add the Directory to Your PATH

To make the script executable from any location, add `~/.local/bin` to your system's `PATH` variable in your `.bashrc` profile.

1. Open your `.bashrc` file:
   ```bash
   nano ~/.bashrc
   ```
2. Scroll to the bottom of the file and add:
   ```bash
   export PATH="$HOME/.local/bin:$PATH"
   ```
3. Save, exit, and apply the changes immediately:
   ```bash
   source ~/.bashrc
   ```

## Usage

Navigate to any directory containing `.pptx` files and run the command:
```bash
pptx2pdf
```

This'll automatically detect all PowerPoint files in current directory and convert them to PDF, saving them in the same folder.
