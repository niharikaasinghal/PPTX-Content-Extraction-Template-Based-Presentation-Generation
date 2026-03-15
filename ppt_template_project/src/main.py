from extractor import extract_content
from template_selector import select_template
from generator import generate_presentation

INPUT_FILE = "../input/input.pptx"
OUTPUT_FILE = "../output/final_presentation.pptx"

def main():

    slides = extract_content(INPUT_FILE)

    templates = [
        "../templates/template1.pptx",
        "../templates/template2.pptx"
    ]

    best_template = select_template(templates, slides)

    generate_presentation(best_template, slides, OUTPUT_FILE)


if __name__ == "__main__":
    main()