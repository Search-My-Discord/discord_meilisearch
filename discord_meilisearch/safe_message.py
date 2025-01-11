from discord import Interaction

MAX_LENGTH: int = 2000


def ensure_safe_lines(
    lines: list[str],
    max_length: int = MAX_LENGTH,
) -> list[str]:
    """Collects safe lines that doesn't exceed Discord's length limit."""
    truncated_content: list[str] = []
    current_length: int = 0
    for line in reversed(lines):
        line_length: int = len(line)
        if current_length + line_length + 1 > max_length:
            break
        truncated_content.append(line)
        current_length += line_length + 1
    if not truncated_content:
        return [lines[0][:max_length]]
    return list(reversed(truncated_content))


async def send_safe_message(
    interaction: Interaction,
    content: str,
    string_template: str = "{}",
) -> None:
    """Sends a message safely within Discord's length limit."""
    template_length: int = len(string_template.format(""))
    available_length: int = MAX_LENGTH - template_length
    lines: list[str] = content.splitlines()
    safe_content: str = "\n".join(ensure_safe_lines(lines, available_length))
    await interaction.response.send_message(string_template.format(safe_content))
