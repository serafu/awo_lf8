import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(file))
    )
)

from logic.category_logic import get_categories

categories = get_categories()

for category in categories:
    print(category)
