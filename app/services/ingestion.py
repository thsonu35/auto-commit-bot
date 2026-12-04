from app.schemas.ingestion import CustomerIngestionRequest


def validate_customer_data(
    request: CustomerIngestionRequest,
) -> dict:
    customer = request.customer

    warnings = []

    # Optional contact information checks
    if not customer.email:
        warnings.append({
            "field": "email",
            "message": "Customer email is missing",
            "severity": "warning",
        })

    if not customer.phone:
        warnings.append({
            "field": "phone",
            "message": "Customer phone number is missing",
            "severity": "warning",
        })

    if not customer.city:
        warnings.append({
            "field": "city",
            "message": "Customer city is missing",
            "severity": "warning",
        })

    return {
        "is_valid": True,
        "source_system": request.source_system,
        "source_record_id": request.source_record_id,
        "quality_status": "warning" if warnings else "passed",
        "warnings": warnings,
    }