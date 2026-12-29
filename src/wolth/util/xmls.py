"""XML utilities."""

from xml.dom import minidom


def pretty(content: str) -> str:
    """Pretty-print an XML string.

    Args:
        content: The XML document as a string.

    Returns:
        The formatted XML string with blank lines removed.
    """
    dom = minidom.parseString(content)
    rendered = dom.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")
    return "\n".join(line for line in rendered.splitlines() if line.strip())
