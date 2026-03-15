from pptx import Presentation

def analyze_template(template):

    prs = Presentation(template)

    layouts = []

    for layout in prs.slide_layouts:

        placeholders = []

        for placeholder in layout.placeholders:
            placeholders.append(placeholder.placeholder_format.type)

        layouts.append(placeholders)

    return layouts