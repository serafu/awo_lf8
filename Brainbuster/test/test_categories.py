import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from logic.category_logic import get_categories

categories = get_categories()

for category in categories:
    print(category)
