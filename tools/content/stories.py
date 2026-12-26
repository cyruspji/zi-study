"""All graded stories: the three parts are kept in separate files to stay readable."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import stories_part1  # noqa: E402
import stories_part2  # noqa: E402
import stories_part3  # noqa: E402

STORIES = stories_part1.STORIES + stories_part2.STORIES_PART2 + stories_part3.STORIES_PART3
