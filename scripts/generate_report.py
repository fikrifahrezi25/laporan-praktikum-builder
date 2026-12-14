#!/usr/bin/env python3
"""
Laporan Praktikum Builder - Document Generator
Generates academic lab reports in .docx format from JSON data and template.

Usage:
    python3 generate_report.py --data <json_file> --template <template.docx> --output <output.docx>
"""

import argparse
import json
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    from PIL import Image
except ImportError as e:
    print(f"Error: Required package not found: {e}", file=sys.stderr)
    print("Install with: pip install python-docx Pillow", file=sys.stderr)
    sys.exit(1)


def add_keep_with_next(paragraph):
    """Add keep_with_next property to prevent page breaks after paragraph."""
    pPr = paragraph._element.get_or_add_pPr()
    keepNext = OxmlElement('w:keepNext')
    pPr.append(keepNext)


def add_code_block(doc, code_text, caption_text, figure_num, is_output=False):
    """
    Add code block with border, monospace font, and caption.
    
    Args:
        doc: Document object
        code_text: Code or output text to display
        caption_text: Caption text for the code block
        figure_num: Figure number (e.g., "5.1")
        is_output: True if this is program output, False if source code
    """
    # Add paragraph for code
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    # Set paragraph formatting
    pPr = para._element.get_or_add_pPr()
    
    # Add shading (light gray background)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), 'F0F0F0' if not is_output else 'FAFAFA')
    pPr.append(shd)
    
    # Add border
    pBdr = OxmlElement('w:pBdr')
    for border_name in ['top', 'left', 'bottom', 'right']:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '4')  # Border width
        border.set(qn('w:space'), '1')
        border.set(qn('w:color'), '666666')
        pBdr.append(border)
    pPr.append(pBdr)
    
    # Add spacing
    spacing = OxmlElement('w:spacing')
    spacing.set(qn('w:before'), '120')
    spacing.set(qn('w:after'), '120')
    pPr.append(spacing)
    
    # Add text with monospace font
    run = para.add_run(code_text)
    run.font.name = 'Courier New'
    run.font.size = Pt(10)
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Courier New')
    
    # Keep with next to prevent orphaning
    add_keep_with_next(para)
    
    # Add caption (same format as image captions)
    caption_para = doc.add_paragraph()
    caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_run = caption_para.add_run(f"Gambar {figure_num}. {caption_text}")
    caption_run.font.italic = True
    caption_run.font.size = Pt(11)
    
    # Add spacing after caption
    spacing = OxmlElement('w:spacing')
    spacing.set(qn('w:after'), '240')
    caption_para._element.get_or_add_pPr().append(spacing)
    
    return para


def add_image_with_caption(doc, image_path, caption_text, figure_num):
    """
    Add image with caption, centered, max width 5.5 inches.
    
    Args:
        doc: Document object
        image_path: Path to image file
        caption_text: Caption text
        figure_num: Figure number (e.g., "1.1")
    """
    # Add paragraph for image
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_keep_with_next(para)  # Keep image with its caption
    
    # Calculate image dimensions
    try:
        with Image.open(image_path) as img:
            width, height = img.size
            max_width = Inches(5.5)
            
            # Calculate proportional height
            if width > 0:
                aspect_ratio = height / width
                img_width = min(Inches(width / 96), max_width)  # Assume 96 DPI
                img_height = img_width * aspect_ratio
            else:
                img_width = max_width
                img_height = Inches(4)
        
        # Add image
        run = para.add_run()
        run.add_picture(str(image_path), width=img_width, height=img_height)
        
    except Exception as e:
        print(f"Warning: Could not add image {image_path}: {e}", file=sys.stderr)
        return None
    
    # Add caption
    caption_para = doc.add_paragraph()
    caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_run = caption_para.add_run(f"Gambar {figure_num}. {caption_text}")
    caption_run.font.italic = True
    caption_run.font.size = Pt(11)
    
    # Add spacing after caption
    spacing = OxmlElement('w:spacing')
    spacing.set(qn('w:after'), '240')
    caption_para._element.get_or_add_pPr().append(spacing)
    
    return caption_para


def set_paragraph_format(para, font_name='Times New Roman', font_size=12, 
                        alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5):
    """
    Set standard paragraph formatting.
    """
    para.alignment = alignment
    
    # Set line spacing
    para.paragraph_format.line_spacing = line_spacing
    
    # Set font for all runs
    for run in para.runs:
        run.font.name = font_name
        run.font.size = Pt(font_size)
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)


def add_heading_with_keep(doc, text, level=1):
    """
    Add heading with keep_with_next property.
    """
    heading = doc.add_heading(text, level=level)
    add_keep_with_next(heading)
    return heading


def generate_report(data_path, template_path, output_path):
    """
    Generate lab report from JSON data and template.
    
    Args:
        data_path: Path to JSON data file
        template_path: Path to template .docx file
        output_path: Path for output .docx file
    """
    # Load data
    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading data file: {e}", file=sys.stderr)
        return False
    
    # Load template
    try:
        doc = Document(template_path)
    except Exception as e:
        print(f"Error loading template: {e}", file=sys.stderr)
        return False
    
    # Clear content after cover (keep only first page)
    paragraphs_to_keep = []
    for para in doc.paragraphs:
        paragraphs_to_keep.append(para)
        # Stop after cover page - typically before first heading
        if para.style.name.startswith('Heading'):
            break
    
    # Remove paragraphs after cover
    for para in doc.paragraphs[len(paragraphs_to_keep):]:
        p = para._element
        p.getparent().remove(p)
    
    # Add page break after cover
    if doc.paragraphs:
        doc.paragraphs[-1].runs[-1].add_break()
    
    # Title
    title_text = data.get('title', 'PRAKTIKUM')
    title = add_heading_with_keep(doc, title_text, level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 1. Materi Singkat
    add_heading_with_keep(doc, '1. Materi Singkat', level=1)
    
    materi = data.get('materi', {})
    
    # A. Definisi dan Fungsi
    add_heading_with_keep(doc, 'A. Definisi dan Fungsi', level=2)
    definisi = materi.get('definisi', '')
    para = doc.add_paragraph(definisi)
    set_paragraph_format(para)
    
    # B. Komponen Utama / Sintaks Dasar
    add_heading_with_keep(doc, 'B. Komponen Utama / Sintaks Dasar', level=2)
    komponen = materi.get('komponen', '')
    para = doc.add_paragraph(komponen)
    set_paragraph_format(para)
    
    # C. Kelebihan & Kekurangan
    if 'kelebihan_kekurangan' in materi:
        add_heading_with_keep(doc, 'C. Kelebihan & Kekurangan', level=2)
        kk = materi['kelebihan_kekurangan']
        para = doc.add_paragraph(kk)
        set_paragraph_format(para)
    
    # 2. Langkah-langkah Pembuatan Program
    add_heading_with_keep(doc, '2. Langkah-langkah Pembuatan Program', level=1)
    
    programs = data.get('programs', [])
    
    # Extract praktikum number from title (e.g., "PRAKTIKUM 5" -> "5")
    praktikum_num = "X"
    title_text = data.get('title', '')
    import re
    match = re.search(r'PRAKTIKUM\s+(\d+)', title_text, re.IGNORECASE)
    if match:
        praktikum_num = match.group(1)
    
    # Global figure counter that increments for ALL figures (screenshots and code blocks)
    figure_counter = 1
    
    for prog_idx, program in enumerate(programs, 1):
        # Program heading (A, B, C, ...)
        prog_letter = chr(64 + prog_idx)  # A=65
        prog_title = program.get('title', f'Program {prog_idx}')
        add_heading_with_keep(doc, f'{prog_letter}. {prog_title}', level=2)
        
        # Description if any
        if 'description' in program:
            para = doc.add_paragraph(program['description'])
            set_paragraph_format(para)
        
        # Track modification counter for each program
        mod_counter = 0
        
        # Process original and modified versions
        for version_type in ['original', 'modified']:
            if version_type not in program:
                continue
            
            version_data = program[version_type]
            
            # Increment modification counter for modified versions
            if version_type == 'modified':
                mod_counter += 1
            
            # Version subheading
            if version_type == 'original':
                version_title = 'Program Original'
            else:
                version_title = f'Program Modifikasi {mod_counter}'
            
            subheading = doc.add_paragraph()
            run = subheading.add_run(version_title)
            run.bold = True
            run.font.size = Pt(12)
            add_keep_with_next(subheading)
            
            # Source code section
            if 'code' in version_data or 'code_screenshot' in version_data:
                code_heading = doc.add_paragraph('Source Code:')
                run = code_heading.runs[0]
                run.bold = True
                add_keep_with_next(code_heading)
                
                # Build caption for source code
                if version_type == 'original':
                    caption = f"Source Code Program {prog_idx}"
                else:
                    caption = f"Source Code Modifikasi {mod_counter} Program {prog_idx}"
                
                if 'code_screenshot' in version_data:
                    # Use screenshot
                    img_path = version_data['code_screenshot']
                    add_image_with_caption(doc, img_path, caption, f"{praktikum_num}.{figure_counter}")
                    figure_counter += 1
                elif 'code' in version_data:
                    # Use code block with caption
                    add_code_block(doc, version_data['code'], caption, f"{praktikum_num}.{figure_counter}", is_output=False)
                    figure_counter += 1
            
            # Output section
            if 'output' in version_data or 'output_screenshot' in version_data:
                output_heading = doc.add_paragraph('Output Program:')
                run = output_heading.runs[0]
                run.bold = True
                add_keep_with_next(output_heading)
                
                # Build caption for output
                if version_type == 'original':
                    caption = f"Output Program {prog_idx}"
                else:
                    caption = f"Output Modifikasi {mod_counter} Program {prog_idx}"
                
                if 'output_screenshot' in version_data:
                    # Use screenshot
                    img_path = version_data['output_screenshot']
                    add_image_with_caption(doc, img_path, caption, f"{praktikum_num}.{figure_counter}")
                    figure_counter += 1
                elif 'output' in version_data:
                    # Use text block with caption
                    add_code_block(doc, version_data['output'], caption, f"{praktikum_num}.{figure_counter}", is_output=True)
                    figure_counter += 1
            
            # Explanation if any
            if 'explanation' in version_data:
                expl_heading = doc.add_paragraph('Penjelasan:')
                run = expl_heading.runs[0]
                run.bold = True
                para = doc.add_paragraph(version_data['explanation'])
                set_paragraph_format(para)
    
    # Save document
    try:
        doc.save(output_path)
        print(f"Report generated successfully: {output_path}")
        return True
    except Exception as e:
        print(f"Error saving document: {e}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(
        description='Generate lab report from JSON data and template'
    )
    parser.add_argument('--data', required=True, help='Path to JSON data file')
    parser.add_argument('--template', required=True, help='Path to template .docx file')
    parser.add_argument('--output', required=True, help='Path for output .docx file')
    
    args = parser.parse_args()
    
    # Validate input files
    if not Path(args.data).exists():
        print(f"Error: Data file not found: {args.data}", file=sys.stderr)
        sys.exit(1)
    
    if not Path(args.template).exists():
        print(f"Error: Template file not found: {args.template}", file=sys.stderr)
        sys.exit(1)
    
    # Generate report
    success = generate_report(args.data, args.template, args.output)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
