from template_analyzer import analyze_template


def score_template(layouts, slides_data):
    """
    Score template based on how well it can support the input slides
    """

    score = 0

    # ---------- TEMPLATE CAPABILITY ----------
    for layout in layouts:

        placeholder_count = len(layout)

        # flexible layouts
        if placeholder_count >= 4:
            score += 25

        elif placeholder_count == 3:
            score += 15

        elif placeholder_count == 2:
            score += 10

        else:
            score += 5

    # ---------- INPUT CONTENT COMPATIBILITY ----------
    for slide in slides_data:

        body_count = len(slide["body"])
        bullet_count = len(slide["bullets"])

        total_content = body_count + bullet_count

        if total_content >= 4:
            score += 10

        elif total_content >= 2:
            score += 5

        else:
            score += 2

    return score


def select_template(templates, slides_data):

    best_template = None
    best_score = -1

    for template in templates:

        layouts = analyze_template(template)

        score = score_template(layouts, slides_data)

        print("\nTemplate:", template)
        print("Layouts detected:", len(layouts))
        print("Score:", score)

        if score > best_score:
            best_score = score
            best_template = template

    print("\nSelected Template:", best_template)

    return best_template