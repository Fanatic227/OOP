from abc import ABC, abstractmethod


class Document(ABC):
    """Abstract document renderer."""

    @abstractmethod
    def render(self, elements: list[tuple[str, object]]) -> str:
        """Render structured elements into target format."""


class PlainText(Document):
    """Plain text document renderer."""

    def render(self, elements: list[tuple[str, object]]) -> str:
        """Render elements as plain text."""
        lines: list[str] = []
        for kind, content in elements:
            if kind == "heading":
                lines.append(str(content).upper())
            elif kind == "paragraph":
                lines.append(str(content))
            elif kind == "list" and isinstance(content, list):
                lines.extend(f"- {item}" for item in content)
        return "\n".join(lines)


class Markdown(Document):
    """Markdown document renderer."""

    def render(self, elements: list[tuple[str, object]]) -> str:
        """Render elements as Markdown."""
        lines: list[str] = []
        for kind, content in elements:
            if kind == "heading":
                lines.append(f"# {content}")
            elif kind == "paragraph":
                lines.append(str(content))
            elif kind == "list" and isinstance(content, list):
                lines.extend(f"* {item}" for item in content)
        return "\n".join(lines)


class Html(Document):
    """HTML document renderer."""

    def render(self, elements: list[tuple[str, object]]) -> str:
        """Render elements as HTML."""
        parts: list[str] = []
        for kind, content in elements:
            if kind == "heading":
                parts.append(f"<h1>{content}</h1>")
            elif kind == "paragraph":
                parts.append(f"<p>{content}</p>")
            elif kind == "list" and isinstance(content, list):
                items_html = "".join(f"<li>{item}</li>" for item in content)
                parts.append(f"<ul>{items_html}</ul>")
        return "".join(parts)