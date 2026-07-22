from jinja2 import Template


def render_message_preview(source: str, context: dict[str, object]) -> str:
    return Template(source).render(**context)
