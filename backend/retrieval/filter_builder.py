"""
Filter Builder

Builds ChromaDB metadata filters
based on the selected retrieval options.
"""
def build_filters(
    document_type=None,
    source=None,
    programming_language=None,
):
    """
    Build ChromaDB metadata filters.
    """

    conditions = []

    if document_type and document_type != "All":
        conditions.append(
            {"document_type": document_type}
        )

    if source and source != "All":
        conditions.append(
            {"source": source}
        )

    if (
        programming_language
        and programming_language != "All"
    ):
        conditions.append(
            {
                "programming_language":
                programming_language
            }
        )

    if len(conditions) == 0:
        return None

    if len(conditions) == 1:
        return conditions[0]

    return {
        "$and": conditions
    }