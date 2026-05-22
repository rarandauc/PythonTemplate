from __future__ import annotations

from pathlib import Path

from document_processor.business.domain.entities import (
    AnalysisEvidence,
    CustomerProfile,
    ServiceRecord,
)
from document_processor.business.domain.value_objects import (
    ConfidenceScore,
    DocumentReference,
)


def test_domain_entities_can_be_instantiated() -> None:
    service = ServiceRecord(
        service_name="Managed Analytics",
        service_category="Analytics",
        evidence_snippets=("Found in service section.",),
    )
    customer = CustomerProfile(
        customer_id="cust-001",
        full_name="Acme Corp",
        segment="Enterprise",
        subscribed_services=(service,),
    )
    evidence = AnalysisEvidence(
        source_reference="page-1",
        extracted_text="Customer Acme Corp uses Managed Analytics.",
    )

    assert customer.subscribed_services[0].service_name == "Managed Analytics"
    assert evidence.source_reference == "page-1"


def test_value_objects_validate_expected_ranges() -> None:
    reference = DocumentReference(
        document_id="doc-001",
        source_path=Path("input.pdf"),
    )
    confidence = ConfidenceScore(0.9)

    assert reference.document_id == "doc-001"
    assert confidence.value == 0.9

