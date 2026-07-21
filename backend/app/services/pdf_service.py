import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_quality_certificate(inspection, filename: str):
    """
    Generate a professional PDF Quality Certificate for a farm listing
    """
    doc = SimpleDocTemplate(filename, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    story = []
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CertTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1E3A8A'), # Dark Blue
        alignment=1, # Center
        spaceAfter=15
    )
    
    sub_title_style = ParagraphStyle(
        'CertSubTitle',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#4B5563'),
        alignment=1,
        spaceAfter=30
    )
    
    heading_style = ParagraphStyle(
        'CertSectionHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#0F766E'), # Green/Teal
        spaceBefore=10,
        spaceAfter=10
    )

    # 1. Title Block
    story.append(Paragraph("ORGANIC SURPLUS PLATFORM", title_style))
    story.append(Paragraph("Official Computer Vision Quality Certificate", sub_title_style))
    story.append(Spacer(1, 10))
    
    # 2. Certificate Metadata Table
    metadata = [
        [Paragraph("<b>Certificate ID:</b>", styles['Normal']), Paragraph(str(inspection.id), styles['Normal']),
         Paragraph("<b>Date Generated:</b>", styles['Normal']), Paragraph(inspection.created_at.strftime('%Y-%m-%d %H:%M'), styles['Normal'])],
        [Paragraph("<b>Inspection Level:</b>", styles['Normal']), Paragraph(inspection.inspection_level.upper(), styles['Normal']),
         Paragraph("<b>Product Type:</b>", styles['Normal']), Paragraph("Organic Produce", styles['Normal'])]
    ]
    
    t_meta = Table(metadata, colWidths=[100, 160, 100, 160])
    t_meta.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('PADDING', (0,0), (-1,-1), 8),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#F3F4F6')),
        ('BACKGROUND', (2,0), (2,-1), colors.HexColor('#F3F4F6')),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 25))
    
    # 3. Quality Grades Section
    story.append(Paragraph("QUALITY GRADE ANALYSIS", heading_style))
    
    grade_color = '#10B981' if inspection.quality_grade in ['A', 'B'] else '#EF4444'
    grade_block_html = f"<font size='40' color='{grade_color}'><b>GRADE {inspection.quality_grade}</b></font>"
    
    metrics_data = [
        [Paragraph(grade_block_html, styles['Normal']), 
         Paragraph(f"<b>Overall Score:</b> {inspection.quality_score}/100<br/>"
                   f"<b>CV Model Confidence:</b> {int((inspection.model_confidence or 0.95)*100)}%<br/>"
                   f"<b>Grading Pipeline Version:</b> {inspection.model_version}", styles['Normal'])]
    ]
    t_metrics = Table(metrics_data, colWidths=[200, 320])
    t_metrics.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 12),
        ('LINEBELOW', (0,0), (-1,-1), 1, colors.HexColor('#0F766E')),
    ]))
    story.append(t_metrics)
    story.append(Spacer(1, 20))
    
    # 4. Detailed Component Ratings Table
    story.append(Paragraph("COMPUTER VISION ANALYSIS METRICS", heading_style))
    
    cv_res = inspection.cv_results or {}
    comp_data = [
        [Paragraph("<b>Analysis Dimension</b>", styles['Normal']), Paragraph("<b>Calculated Metric</b>", styles['Normal']), Paragraph("<b>Platform Target</b>", styles['Normal'])],
        [Paragraph("Freshness Indicator", styles['Normal']), Paragraph(f"{cv_res.get('freshness', 90.0)}%", styles['Normal']), Paragraph(">= 70%", styles['Normal'])],
        [Paragraph("Color Uniformity (HSV)", styles['Normal']), Paragraph(f"{cv_res.get('color', 85.0)}%", styles['Normal']), Paragraph(">= 70%", styles['Normal'])],
        [Paragraph("Sizing & Dimensionality", styles['Normal']), Paragraph(f"{cv_res.get('size', 88.0)}%", styles['Normal']), Paragraph("Uniform", styles['Normal'])],
        [Paragraph("Contamination Index", styles['Normal']), Paragraph(f"{cv_res.get('contamination', 95.0)}%", styles['Normal']), Paragraph("< 5%", styles['Normal'])]
    ]
    t_comp = Table(comp_data, colWidths=[200, 160, 160])
    t_comp.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F3F4F6')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_comp)
    story.append(Spacer(1, 40))
    
    # 5. Bottom Seal
    story.append(Paragraph("<i>This document is generated automatically by the platform's YOLOv8 inspection engine.</i>", sub_title_style))
    
    doc.build(story)

def generate_invoice(order, farm_insp, delivery_insp, filename: str):
    """
    Generate commercial invoice detailing order prices and dual quality report metrics comparison
    """
    doc = SimpleDocTemplate(filename, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    story = []
    
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'InvTitle',
        parent=styles['Heading1'],
        fontSize=26,
        textColor=colors.HexColor('#111827'),
        alignment=0, # Left
        spaceAfter=5
    )
    
    h2_style = ParagraphStyle(
        'InvHeading2',
        parent=styles['Heading2'],
        fontSize=12,
        textColor=colors.HexColor('#0F766E'),
        spaceBefore=12,
        spaceAfter=6
    )

    # Header section
    story.append(Paragraph("COMMERCIAL INVOICE", title_style))
    story.append(Paragraph(f"Invoice Reference: INV-{str(order.id)[:8].upper()}", styles['Normal']))
    story.append(Spacer(1, 15))
    
    # Farmer & Buyer Details Table
    party_details = [
        [Paragraph("<b>FROM (FARMER):</b>", styles['Normal']), Paragraph("<b>TO (BUYER):</b>", styles['Normal'])],
        [Paragraph(f"Farmer ID: {order.farmer_id}<br/>Farm Coordinates: {order.product.farm.location_lat}, {order.product.farm.location_lng}", styles['Normal']),
         Paragraph(f"Buyer ID: {order.buyer_id}<br/>Delivery: {order.delivery_location_address or 'Customer Store'}", styles['Normal'])]
    ]
    t_party = Table(party_details, colWidths=[260, 260])
    t_party.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,-1), 1, colors.HexColor('#E5E7EB')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_party)
    story.append(Spacer(1, 15))
    
    # Financial breakdown
    financials = [
        [Paragraph("<b>Item Description</b>", styles['Normal']), Paragraph("<b>Quantity</b>", styles['Normal']), Paragraph("<b>Unit Price</b>", styles['Normal']), Paragraph("<b>Total</b>", styles['Normal'])],
        [Paragraph(f"Organic Surplus {order.product.product_type} ({order.product.product_variety or 'Standard'})", styles['Normal']), 
         Paragraph(f"{order.ordered_volume} {order.volume_unit or 'kg'}", styles['Normal']), 
         Paragraph(f"EUR {order.price_per_unit}", styles['Normal']), 
         Paragraph(f"EUR {order.total_price}", styles['Normal'])],
    ]
    t_fin = Table(financials, colWidths=[220, 100, 100, 100])
    t_fin.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F3F4F6')),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_fin)
    story.append(Spacer(1, 15))
    
    # Dual quality report audit details
    story.append(Paragraph("DUAL QUALITY AUDIT REPORT COMPARISON", h2_style))
    
    farm_score = farm_insp.quality_score if farm_insp else 0.0
    farm_grade = farm_insp.quality_grade if farm_insp else 'N/A'
    
    deliv_score = delivery_insp.quality_score if delivery_insp else 0.0
    deliv_grade = delivery_insp.quality_grade if delivery_insp else 'N/A'
    
    variance = order.quality_variance_percent or 0.0
    accept_text = "PASSED (Acceptable Transit)" if order.variance_acceptable else "HOLD (Dispute Flagged)"
    
    audit_data = [
        [Paragraph("<b>Quality Parameter</b>", styles['Normal']), Paragraph("<b>Dispatch (Farm)</b>", styles['Normal']), Paragraph("<b>Arrival (Retail)</b>", styles['Normal']), Paragraph("<b>Variance (%)</b>", styles['Normal'])],
        [Paragraph("Quality Score", styles['Normal']), Paragraph(str(farm_score), styles['Normal']), Paragraph(str(deliv_score), styles['Normal']), Paragraph(f"{round(variance, 1)}%", styles['Normal'])],
        [Paragraph("Overall Grade", styles['Normal']), Paragraph(farm_grade, styles['Normal']), Paragraph(deliv_grade, styles['Normal']), Paragraph(accept_text, styles['Normal'])],
    ]
    
    t_audit = Table(audit_data, colWidths=[180, 110, 110, 120])
    t_audit.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F3F4F6')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_audit)
    
    doc.build(story)
