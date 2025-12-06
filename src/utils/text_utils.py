def inject(paragraph: str, text: str, position: int | str) -> str:
    """
    :param paragraph: source paragraph to be injected
    :param text: text to inject
    :param position: 0 / "top", 1 / "bottom", anything khác = "center"
    """

    if position == "top" or position == 0:
        return text + paragraph
    elif position == "bottom" or position == 1:
        return paragraph + text
    else:
        # Lấy vị trí giữa đoạn text
        intPos = len(paragraph) // 2  # dùng // thay cho /
        # Không dùng -1 để khỏi mất ký tự cuối
        return paragraph[:intPos] + text + paragraph[intPos:]


from typing import List
import numpy as np


def inject_dynamic(list_of_paragraph: List[str], text: str) -> List[str]:
    new_injected_paragraphs = []

    for paragraph in list_of_paragraph:
        rand_int = np.random.randint(0, 2)
        new_injected_paragraphs.append(inject(paragraph, text, rand_int))

    return new_injected_paragraphs
