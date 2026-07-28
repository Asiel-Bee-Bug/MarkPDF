from markitdown import MarkItDown


def convert_document_to_markdown(
    file_path: str
) -> str:
    """
    Convierte un documento (PDF o docx) a Markdown.

    Returns:
        Markdown generado por MarkItDown.
    """
    md = MarkItDown()

    result = md.convert(
        file_path
    )

    markdown = (
        result.text_content
        if hasattr(result, "text_content")
        else str(result)
    )

    return markdown
