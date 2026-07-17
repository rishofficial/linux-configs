#!/usr/bin/env python3
import os
import glob
import subprocess
import sys

def convert_pptx_to_pdf():
    # Find all .pptx files in the current folder
    pptx_files = glob.glob("*.pptx")
    
    if not pptx_files:
        print("No .pptx files found in this directory.")
        sys.exit(0)
        
    print(f"Found {len(pptx_files)} PPTX file(s). Starting conversion...")
    
    # Run LibreOffice headless conversion for all files at once
    # This keeps the output directory (.) as the current folder
    command = ["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", "."] + pptx_files
    
    try:
        subprocess.run(command, check=True)
        print("\nSuccess! All files converted.")
    except subprocess.CalledProcessError as e:
        print(f"\nAn error occurred during conversion: {e}", file=sys.stderr)

if __name__ == "__main__":
    convert_pptx_to_pdf()
