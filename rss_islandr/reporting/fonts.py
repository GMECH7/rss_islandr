"""
Fonts of the PDF report.

The standard PDF fonts of ReportLab (Helvetica, Times, Courier) are not embedded in the PDF and cover only Western
European characters, so Greek text is drawn as black boxes. The report embeds Liberation Sans instead (SIL Open
Font License, see ``static/fonts/LICENSE-LiberationSans.txt``). It has the same character widths as Helvetica and
Arial, so the layout of the report does not change, and it covers Greek.
"""

from reportlab.lib.styles import StyleSheet1
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from rss_islandr.core.config_parser import FONTS_DIR

FONT_REGULAR = "LiberationSans"
FONT_BOLD = "LiberationSans-Bold"


def register_report_fonts() -> None:
    """Register the report fonts with ReportLab (once), so that <b> in paragraphs also uses the bold font."""
    if FONT_REGULAR in pdfmetrics.getRegisteredFontNames():
        return
    pdfmetrics.registerFont(TTFont(FONT_REGULAR, str(FONTS_DIR / "LiberationSans-Regular.ttf")))
    pdfmetrics.registerFont(TTFont(FONT_BOLD, str(FONTS_DIR / "LiberationSans-Bold.ttf")))
    # No italic files are bundled; italic text falls back to the upright fonts
    pdfmetrics.registerFontFamily(
        FONT_REGULAR, normal=FONT_REGULAR, bold=FONT_BOLD, italic=FONT_REGULAR, boldItalic=FONT_BOLD
    )


def use_report_fonts(styles: StyleSheet1) -> None:
    """Replace the Helvetica fonts of a ReportLab style sheet (eg. getSampleStyleSheet) with the report fonts."""
    for style in styles.byName.values():
        font_name = getattr(style, "fontName", "")
        if font_name.startswith("Helvetica"):
            style.fontName = FONT_BOLD if "Bold" in font_name else FONT_REGULAR
