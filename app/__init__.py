"""
CinemaPipe - Autonomous Film Studio
AI-powered movie generation system
"""

__version__ = "1.0.0"
__author__ = "MiniMax Agent"

from .director import parse_screenplay
from .assembler import assemble_film
from .comet_wrapper import CometWrapper, comet

__all__ = ['parse_screenplay', 'assemble_film', 'CometWrapper', 'comet']