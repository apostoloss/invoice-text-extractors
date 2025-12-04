#!/usr/bin/env python3
"""
Extract text from electricity invoice PDFs
"""
import PyPDF2
from pathlib import Path

def extract_text_from_pdf(pdf_path, output_dir):
    """Extract text from a single PDF file using PyPDF2"""
    pdf_name = Path(pdf_path).stem
    output_file = output_dir / f"{pdf_name}.txt"
    
    text_content = []
    
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            print(f"Processing: {pdf_path}")
            print(f"  - Number of pages: {len(pdf_reader.pages)}")
            
            for page_num, page in enumerate(pdf_reader.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text_content.append(f"\n--- Page {page_num} ---\n")
                    text_content.append(page_text)
        
        # Write extracted text to file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("".join(text_content))
        
        return True, output_file
        
    except Exception as e:
        print(f"Error processing {pdf_path}: {str(e)}")
        return False, None

def main():
    # Set up paths
    workspace_dir = Path("./power/zenith-invoices")
    output_dir = workspace_dir / "extracted_text"
    
    # Create output directory
    output_dir.mkdir(exist_ok=True)
    
    # Find all PDF files
    pdf_files = list(workspace_dir.glob("ElectricityInvoice_*.pdf"))
    pdf_files.sort()  # Sort by filename
    
    print(f"Found {len(pdf_files)} PDF files to process")
    print(f"Output directory: {output_dir}")
    print("-" * 60)
    
    successful = 0
    failed = 0
    
    for pdf_file in pdf_files:
        success, output_file = extract_text_from_pdf(pdf_file, output_dir)
        if success:
            successful += 1
            if output_file:
                file_size = output_file.stat().st_size
                print(f"✓ Extracted to: {output_file} ({file_size} bytes)")
        else:
            failed += 1
        print()
    
    print("=" * 60)
    print(f"Summary:")
    print(f"  Total PDFs: {len(pdf_files)}")
    print(f"  Successful: {successful}")
    print(f"  Failed: {failed}")
    print(f"  Output files saved in: {output_dir}")
    
    # List the output files
    if output_dir.exists():
        print(f"\n\nGenerated text files:")
        for txt_file in output_dir.glob("ElectricityInvoice_*.txt"):
            file_size = txt_file.stat().st_size
            print(f"  - {txt_file.name} ({file_size} bytes)")

if __name__ == "__main__":
    main()