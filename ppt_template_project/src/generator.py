from pptx import Presentation
from copy import deepcopy


def duplicate_slide(prs, slide_index):
    """
    Duplicate a slide from the template.
    This preserves all shapes, design, and layout.
    """

    source = prs.slides[slide_index]

    blank_layout = prs.slide_layouts[6]  # blank layout
    new_slide = prs.slides.add_slide(blank_layout)

    for shape in source.shapes:
        new_slide.shapes._spTree.insert_element_before(
            deepcopy(shape.element), 'p:extLst'
        )

    return new_slide


def fill_slide_content(slide, slide_data):
    """
    Replace text inside the duplicated slide.
    """

    content = []

    if slide_data["title"]:
        content.append(slide_data["title"])

    content.extend(slide_data["body"])
    content.extend(slide_data["bullets"])

    text_index = 0

    for shape in slide.shapes:

        if not shape.has_text_frame:
            continue

        if text_index >= len(content):
            break

        text_frame = shape.text_frame
        text_frame.clear()

        p = text_frame.paragraphs[0]
        p.text = content[text_index]

        text_index += 1


def generate_presentation(template_path, slides_data, output_path):
    """
    Generate final presentation using template slide duplication.
    """

    prs = Presentation(template_path)

    template_slide_index = 0  # use first slide as template

    for slide_data in slides_data:

        new_slide = duplicate_slide(prs, template_slide_index)

        fill_slide_content(new_slide, slide_data)

    # remove the original template slide
    rId = prs.slides._sldIdLst[0].rId
    prs.part.drop_rel(rId)
    del prs.slides._sldIdLst[0]

    prs.save(output_path)