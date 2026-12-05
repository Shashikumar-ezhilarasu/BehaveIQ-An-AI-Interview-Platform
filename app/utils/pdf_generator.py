"""
PDF Report Generator for Interview Results.
Creates professional PDF reports with interview summary and detailed feedback.
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime
from typing import Dict, List, Any
import os


class InterviewPDFGenerator:
    """
    Generates professional PDF reports for completed interviews.
    """
    
    def __init__(self, output_dir: str = "reports"):
        """
        Initialize PDF generator.
        
        Args:
            output_dir: Directory to save PDF reports
        """
        self.output_dir = output_dir
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Setup styles
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles for the report."""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Section header style
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
            spaceBefore=20,
            fontName='Helvetica-Bold'
        ))
        
        # Subsection style
        self.styles.add(ParagraphStyle(
            name='SubSection',
            parent=self.styles['Heading3'],
            fontSize=12,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=8,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
        
        # Body text
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=10,
            textColor=colors.HexColor('#333333'),
            spaceAfter=6,
            alignment=TA_LEFT
        ))
    
    def generate_report(
        self,
        session_id: str,
        summary: Dict[str, Any],
        questions_and_answers: List[Dict[str, Any]]
    ) -> str:
        """
        Generate a complete interview report PDF.
        
        Args:
            session_id: Interview session ID
            summary: Interview summary dictionary
            questions_and_answers: List of Q&A with scores
            
        Returns:
            Path to generated PDF file
        """
        # Create filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"interview_report_{session_id}_{timestamp}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        
        # Create PDF document
        doc = SimpleDocTemplate(
            filepath,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        # Build content
        story = []
        
        # Add header
        story.extend(self._build_header(summary))
        
        # Add executive summary
        story.extend(self._build_executive_summary(summary))
        
        # Add score breakdown
        story.extend(self._build_score_breakdown(summary))
        
        # Add detailed Q&A
        story.extend(self._build_detailed_qa(questions_and_answers))
        
        # Build PDF
        doc.build(story)
        
        return filepath
    
    def _build_header(self, summary: Dict[str, Any]) -> List:
        """Build report header section."""
        elements = []
        
        # Title
        title = Paragraph("Interview Evaluation Report", self.styles['CustomTitle'])
        elements.append(title)
        elements.append(Spacer(1, 0.2 * inch))
        
        # Candidate info table
        role_display = summary['role'].replace('_', ' ').title()
        
        info_data = [
            ['Session ID:', summary['session_id']],
            ['Candidate ID:', summary['candidate_id']],
            ['Position:', role_display],
            ['Interview Date:', summary['started_at'][:10]],
            ['Duration:', self._calculate_duration(summary['started_at'], summary['ended_at'])]
        ]
        
        info_table = Table(info_data, colWidths=[2*inch, 4*inch])
        info_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#2c3e50')),
            ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
            ('ALIGN', (1, 0), (1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        
        elements.append(info_table)
        elements.append(Spacer(1, 0.3 * inch))
        
        return elements
    
    def _build_executive_summary(self, summary: Dict[str, Any]) -> List:
        """Build executive summary section."""
        elements = []
        
        # Section header
        header = Paragraph("Executive Summary", self.styles['SectionHeader'])
        elements.append(header)
        
        # Recommendation box
        rec_color = self._get_recommendation_color(summary['recommendation'])
        
        rec_data = [[
            Paragraph(f"<b>Recommendation:</b> {summary['recommendation']}", self.styles['CustomBody']),
            Paragraph(f"<b>Confidence:</b> {summary['confidence_percentage']:.0f}%", self.styles['CustomBody'])
        ]]
        
        rec_table = Table(rec_data, colWidths=[3.5*inch, 2.5*inch])
        rec_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), rec_color),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('PADDING', (0, 0), (-1, -1), 12),
            ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#2c3e50')),
        ]))
        
        elements.append(rec_table)
        elements.append(Spacer(1, 0.2 * inch))
        
        # AI Evaluation Summary label
        ai_label = Paragraph("<b>AI Evaluation Summary (Generated by Gemini):</b>", self.styles['CustomBody'])
        elements.append(ai_label)
        elements.append(Spacer(1, 0.05 * inch))
        
        # Summary text
        summary_para = Paragraph(summary['summary_text'], self.styles['CustomBody'])
        elements.append(summary_para)
        elements.append(Spacer(1, 0.3 * inch))
        
        return elements
    
    def _build_score_breakdown(self, summary: Dict[str, Any]) -> List:
        """Build score breakdown section."""
        elements = []
        
        # Section header
        header = Paragraph("Performance Breakdown", self.styles['SectionHeader'])
        elements.append(header)
        
        # Scores table
        score_data = [
            ['Metric', 'Score', 'Rating'],
            ['Overall Score', f"{summary['overall_score']:.1f}/100", self._get_rating(summary['overall_score'])],
            ['Technical Skills', f"{summary['technical_score']:.1f}/100", self._get_rating(summary['technical_score'])],
            ['Behavioral Competency', f"{summary['behavioral_score']:.1f}/100", self._get_rating(summary['behavioral_score'])],
            ['Communication', f"{summary['communication_score']:.1f}/100", self._get_rating(summary['communication_score'])],
        ]
        
        score_table = Table(score_data, colWidths=[2.5*inch, 1.5*inch, 2*inch])
        score_table.setStyle(TableStyle([
            # Header row
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            
            # Data rows
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ALIGN', (0, 1), (0, -1), 'LEFT'),
            ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
            
            # Grid
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('PADDING', (0, 0), (-1, -1), 8),
            
            # Alternating row colors
            ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor('#ecf0f1')),
            ('BACKGROUND', (0, 3), (-1, 3), colors.HexColor('#ecf0f1')),
        ]))
        
        elements.append(score_table)
        elements.append(Spacer(1, 0.3 * inch))
        
        return elements
    
    def _build_detailed_qa(self, questions_and_answers: List[Dict[str, Any]]) -> List:
        """Build detailed question and answer section."""
        elements = []
        
        # Section header
        header = Paragraph("Detailed Question-by-Question Analysis", self.styles['SectionHeader'])
        elements.append(header)
        elements.append(Spacer(1, 0.1 * inch))
        
        for idx, qa in enumerate(questions_and_answers, 1):
            # Question number and type
            q_header = Paragraph(
                f"<b>Question {idx}</b> ({qa['question_type']})",
                self.styles['SubSection']
            )
            elements.append(q_header)
            
            # Question text
            question = Paragraph(f"<i>{qa['question']}</i>", self.styles['CustomBody'])
            elements.append(question)
            elements.append(Spacer(1, 0.1 * inch))
            
            # Candidate answer
            answer_label = Paragraph("<b>Candidate's Answer:</b>", self.styles['CustomBody'])
            elements.append(answer_label)
            answer = Paragraph(qa['answer'], self.styles['CustomBody'])
            elements.append(answer)
            elements.append(Spacer(1, 0.1 * inch))
            
            # Scores
            scores_text = f"<b>AI Evaluation Score (by Gemini):</b> {qa['score']:.1f}/100 | <b>Communication:</b> {qa['communication_score']:.1f}/100"
            scores = Paragraph(scores_text, self.styles['CustomBody'])
            elements.append(scores)
            elements.append(Spacer(1, 0.1 * inch))
            
            # Strengths
            if qa['strengths']:
                strengths_label = Paragraph("<b>Strengths Identified by AI:</b>", self.styles['CustomBody'])
                elements.append(strengths_label)
                for strength in qa['strengths']:
                    strength_item = Paragraph(f"• {strength}", self.styles['CustomBody'])
                    elements.append(strength_item)
                elements.append(Spacer(1, 0.05 * inch))
            
            # Improvements
            if qa['improvements']:
                improvements_label = Paragraph("<b>AI-Suggested Improvements:</b>", self.styles['CustomBody'])
                elements.append(improvements_label)
                for improvement in qa['improvements']:
                    improvement_item = Paragraph(f"• {improvement}", self.styles['CustomBody'])
                    elements.append(improvement_item)
            
            # Separator between questions
            elements.append(Spacer(1, 0.2 * inch))
            
            # Page break after every 3 questions for readability
            if idx % 3 == 0 and idx < len(questions_and_answers):
                elements.append(PageBreak())
        
        return elements
    
    def _calculate_duration(self, start: str, end: str) -> str:
        """Calculate interview duration."""
        try:
            start_dt = datetime.fromisoformat(start.replace('Z', '+00:00'))
            end_dt = datetime.fromisoformat(end.replace('Z', '+00:00'))
            duration = end_dt - start_dt
            
            minutes = int(duration.total_seconds() / 60)
            return f"{minutes} minutes"
        except:
            return "N/A"
    
    def _get_recommendation_color(self, recommendation: str) -> colors.Color:
        """Get background color based on recommendation."""
        if "Strong Hire" in recommendation:
            return colors.HexColor('#d4edda')  # Light green
        elif "Hire" in recommendation:
            return colors.HexColor('#d1ecf1')  # Light blue
        elif "Strong No Hire" in recommendation:
            return colors.HexColor('#f8d7da')  # Light red
        else:
            return colors.HexColor('#fff3cd')  # Light yellow
    
    def _get_rating(self, score: float) -> str:
        """Convert numeric score to rating."""
        if score >= 90:
            return "Excellent"
        elif score >= 80:
            return "Very Good"
        elif score >= 70:
            return "Good"
        elif score >= 60:
            return "Satisfactory"
        elif score >= 50:
            return "Below Average"
        else:
            return "Poor"


# Singleton instance
pdf_generator = InterviewPDFGenerator()
