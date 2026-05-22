from __future__ import annotations

from typing import Protocol

from document_processor.business.domain.entities import CustomerProfile
from document_processor.business.domain.value_objects import DocumentReference


class CustomerProfileRepository(Protocol):
    async def save(
        self,
        document_reference: DocumentReference,
        customer_profile: CustomerProfile,
    ) -> None: ...


class AnalysisAuditRepository(Protocol):
    async def save_audit_entry(
        self,
        correlation_id: str,
        details: str,
    ) -> None: ...

