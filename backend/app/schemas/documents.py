from pydantic import BaseModel, Field
from typing import List, Optional

class TechStackInfo(BaseModel):
    """
    Represents a single technology or stack component identified within a section.
    This provides a structured view of the tools mentioned.
    """
    name: str = Field(
        ...,
        description="The name of the technology, framework, or service.",
        example="PostgreSQL"
    )
    category: str = Field(
        ...,
        description="The category of the technology (e.g., Database, Authentication, API Gateway).",
        example="Database"
    )


class ExtractedSection(BaseModel):
    """
    Represents a single 'card' in the processing dashboard UI.
    Each card corresponds to a relevant section of the PRD that was extracted.
    """
    section_title: Optional[str] = Field(
        None,
        description="The title of the PRD section, if available.",
        example="5.1. Data Persistence"
    )
    section_number: Optional[str] = Field(
        None,
        description="The section number (e.g., '4.2', 'Appendix A').",
        example="5.1"
    )
    detected_keywords: List[str] = Field(
        ...,
        description="A list of keywords that triggered the information extraction for this section.",
        example=["database", "persistence", "storage"]
    )
    tech_stack: List[TechStackInfo] = Field(
        ...,
        description="A structured list of the technology stack identified in this section."
    )
    source_text: str = Field(
        ...,
        description="The raw text snippet from the PRD from which this information was extracted. Used for grounding."
    )


class ProcessingResult(BaseModel):
    """
    Defines the complete, structured output after a PRD has been processed.
    This is the main object returned to the frontend for the 'Process' phase dashboard.
    """
    document_id: str = Field(
        ...,
        description="A unique identifier for the processed document.",
        example="doc_1a2b3c4d5e"
    )
    document_name: str = Field(
        ...,
        description="The original filename of the uploaded PRD.",
        example="ecommerce_prd_v2.pdf"
    )
    extracted_data: List[ExtractedSection] = Field(
        ...,
        description="A list of all structured sections extracted from the document."
    )