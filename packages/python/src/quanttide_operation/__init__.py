"""
quanttide-operation — 产品运营工具箱

产品运营领域的共享能力。
"""

from .feedback import Feedback
from .map import Journey, Placement, StoryMap
from .relation import FeedbackToStory
from .story import Criterion, Story, StoryBody

__all__ = [
    "DOMAIN",
    "__version__",
    "Feedback",
    "FeedbackToStory",
    "Journey",
    "Placement",
    "StoryMap",
    "Story",
    "StoryBody",
    "Criterion",
]

__version__ = "0.1.1"

#: 领域英文名
DOMAIN = "product-operation"
