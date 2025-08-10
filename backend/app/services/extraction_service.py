# backend/app/services/extraction_service.py

import langextract as lx
from app.schemas.documents import ExtractedSection
from typing import List

class ExtractionService:
    def extract_and_structure_data(self, prd_text: str) -> List[ExtractedSection]:
        """Extract structured data from the PRD text using LangExtract."""
        prompt = (
            "Extract the technology stack and related information from the PRD text."
        )
        examples = [
            lx.data.ExampleData(
                text="The system will utilize PostgreSQL for data storage.",
                extractions=[
                    lx.data.Extraction(
                        extraction_class="database",
                        extraction_text="PostgreSQL",
                        attributes={"type": "Database"}
                    ),
                ]
            )
        ]

        result = lx.extract(
            text_or_documents=prd_text,
            prompt_description=prompt,
            examples=examples,
            model_id="gemini-2.5-pro"
        )

        extracted_sections = []
        for extraction in result.extractions:
            # Transform the raw output into ExtractedSection objects
            section = ExtractedSection(
                section_title="Section Title",  # Placeholder, adjust as needed
                section_number="1.1",           # Placeholder, adjust as needed
                detected_keywords=["example"],   # Adjust these based on extraction logic
                tech_stack=[{"name": extraction.extraction_text, "category": extraction.extraction_class}],
                source_text=prd_text  # You might want to extract more context
            )
            extracted_sections.append(section)

        return extracted_sections
