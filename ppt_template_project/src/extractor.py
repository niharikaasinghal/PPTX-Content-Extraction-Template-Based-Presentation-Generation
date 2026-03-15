from pptx import Presentation
import json


def extract_content(input_file):

    prs = Presentation(input_file)

    slides_data = []

    for slide in prs.slides:

        slide_info = {
            "title": "",
            "body": [],
            "bullets": []
        }

        for shape in slide.shapes:

            if not shape.has_text_frame:
                continue

            # ----- TITLE -----
            if shape == slide.shapes.title:
                slide_info["title"] = shape.text.strip()
                continue

            # ----- BODY -----
            for para in shape.text_frame.paragraphs:

                text = para.text.strip()

                if text == "":
                    continue

                if para.level == 0:
                    slide_info["body"].append(text)

                else:
                    slide_info["bullets"].append(text)

        slides_data.append(slide_info)

    with open("../extracted/content.json", "w") as f:
        json.dump(slides_data, f, indent=4)

    return slides_data